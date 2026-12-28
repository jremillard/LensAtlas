"""US10948694B2/embodiment-3: miniature camera lens, 6 elements, 3.525 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.525 / 2.2
HALF_FIELD = 39.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.568, 0.214, (1.6613, 20.37)),
    (1.283, 0.057, None),
    (1.66, 0.503, (1.5445, 55.99)),
    (9.995, 0.151, None),  # 5
    (2.064, 0.232, (1.5445, 55.99)),
    (2.802, 0.366, None),
    (-5.526, 0.368, (1.5352, 56.09)),
    (-2.272, 0.256, None),
    (-0.87, 0.36, (1.8929, 20.36)),  # 10
    (-1.25, 0.03, None),
    (1.601, 1.02, (1.5352, 56.09)),
    (1.378, 0.833, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58713, -9.5503e-02, 3.7104e-02, -1.1193e-01, -3.0578e-02, 6.5481e-02, 2.0336e-01, -2.2353e-01),
    3: (-1.4594, -1.0455e-01, 2.1903e-01, -2.9081e-01, -2.8885e-01, 3.838e-01, 4.7928e-01, -5.7534e-01),
    4: (1.5406, -1.2711e-01, 1.8619e-01, -2.1957e-01, -2.2679e-01, 1.0558e-01, 3.7737e-01, -3.3606e-01),
    5: (-350.0, -1.6629e-01, 9.7818e-02, -8.99e-02, 7.9367e-02, -5.7485e-02, -1.7438e-01, 1.9197e-01),
    6: (-3.1452, -1.8214e-01, 5.5169e-03, -6.7243e-02, 1.3134e-01, 4.9325e-03, -2.8238e-01, 2.6781e-01),
    7: (-0.20114, -7.9559e-02, -1.157e-01, -5.611e-04, 1.2795e-01, -9.7695e-02, -1.071e-01, 1.1641e-01),
    8: (0.0, -1.673e-01, 2.7841e-03, -6.9015e-02, -2.2778e-02, 4.1897e-02, 2.3644e-02, -2.7665e-02),
    9: (2.9894, -1.1697e-01, 2.0717e-02, 1.3499e-02, -1.4746e-02, 1.3359e-02, 1.818e-02, 4.5748e-03),
    10: (-4.2069, -9.1271e-02, -6.7845e-03, -2.8371e-02, 9.1178e-03, 1.0816e-02, -8.5369e-03, -3.0504e-03),
    11: (-3.4269, -7.3021e-03, -2.6075e-02, 3.4029e-03, 1.3317e-03, 2.759e-04, 3.533e-04, 1.8834e-05),
    12: (-9.6487, -1.1781e-01, 1.9688e-02, 4.5278e-04, 1.837e-06, -6.0158e-05, -2.263e-05, 5.9733e-06),
    13: (-5.0815, -4.9401e-02, 1.0718e-02, -1.7452e-03, 1.1211e-04, -1.1899e-06, -3.5817e-07, 1.5188e-08),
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
