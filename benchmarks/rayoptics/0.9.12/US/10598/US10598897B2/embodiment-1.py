"""US10598897B2/embodiment-1: miniature camera lens, 6 elements, 3.793 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.793 / 2.2
HALF_FIELD = 37.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.318, 0.25, (1.5352, 56.09)),
    (1.617, 0.03, None),
    (1.179, 0.2, (1.5449, 55.93)),
    (1.891, 0.255, None),  # 5
    (2.215, 0.212, (2.0018, 19.32)),
    (1.644, 0.114, None),
    (5.554, 0.707, (1.5352, 56.09)),
    (-2.662, 1.142, None),
    (-57.75, 0.587, (1.5352, 56.09)),  # 10
    (-0.85, 0.05, None),
    (14.29, 0.439, (1.7292, 54.67)),
    (0.795, 0.504, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.035465, -3.5279e-02, 9.7705e-02, -5.2964e-02, 4.6346e-02, -1.8177e-02, 7.6823e-02, -2.612e-02),
    3: (-10.952, -2.3703e-01, 2.242e-01, 2.3215e-01, -3.9794e-01, 2.2983e-02, 2.6167e-01, 1.7111e-02),
    4: (0.26019, -3.8764e-01, 1.97e-01, -2.6251e-01, -1.6103e-01, 1.446e-01, 2.2639e-01, -1.8336e-01),
    5: (0.9808, 1.7934e-01, -3.2348e-01, 1.3804e-02, 2.6471e-02, 5.3631e-02, -2.0575e-03, -4.5054e-02),
    6: (-0.34216, -2.2961e-01, 1.0235e-01, -4.8445e-03, 3.2886e-04, -3.0739e-02, -2.1692e-02, 2.0992e-02),
    7: (-0.27053, -2.6915e-01, 1.3767e-01, -4.8165e-02, -8.0938e-03, -2.2828e-03, 4.0107e-03, 1.6585e-03),
    8: (-30.447, 2.4146e-02, -1.2317e-02, -1.3168e-02, 5.163e-03, 5.5445e-03, 8.3111e-05, -1.096e-03),
    9: (0.56671, -2.4962e-02, 3.8848e-03, -4.8658e-03, 2.6549e-04, 1.0484e-03, 6.8739e-04, 1.3348e-04),
    10: (0.0, -1.0353e-02, -5.6764e-03, 8.2355e-04, 6.6816e-05, -1.027e-04, -2.4707e-04, 8.0992e-05),
    11: (-5.9107, 7.3554e-04, -6.5895e-03, 5.4327e-03, -3.4686e-04, -1.5431e-04, -3.0388e-05, 1.2421e-05),
    12: (21.005, -8.6056e-02, 1.453e-02, 1.2818e-03, -1.5396e-04, -6.0369e-05, -9.9216e-06, 2.5137e-06),
    13: (-6.2509, -4.9023e-02, 1.2487e-02, -2.0596e-03, 1.2543e-04, 1.3599e-05, -2.8811e-06, 1.306e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
