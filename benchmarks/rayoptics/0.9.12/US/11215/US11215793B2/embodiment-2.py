"""US11215793B2/embodiment-2: wide-angle lens, 6 elements, 3.146 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.146 / 2.4
HALF_FIELD = 45.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (2.908, 0.22, (1.5445, 55.99)),
    (4.279, 0.035, None),
    (3.435, 0.359, (1.5445, 55.99)),
    (9.462, 0.129, None),  # 5
    (1.725, 0.23, (1.6613, 20.37)),
    (1.962, 0.313, None),
    (-5.915, 0.442, (1.5352, 56.09)),
    (-1.759, 0.212, None),
    (-0.811, 0.365, (1.6713, 19.24)),  # 10
    (-1.609, 0.034, None),
    (1.012, 0.918, (1.5352, 56.09)),
    (1.227, 0.929, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.55198, -6.9664e-02, 1.0608e-01, -8.5805e-01, 8.9321e-01, 1.6196e+00, -4.3488e+00, 2.4393e+00),
    3: (21.566, 1.5119e-01, -2.1504e-01, -1.5312e+00, -2.7024e-01, 4.9115e+00, -9.3518e-01, -5.5274e+00),
    4: (10.737, 2.2975e-01, -2.8495e-01, -7.4309e-01, -9.8265e-01, 1.6378e+00, 4.3209e+00, -6.7999e+00),
    5: (0.0, -1.8336e-01, 1.9568e-01, -3.2366e-01, -9.9404e-02, 1.4561e-01, -1.7131e-01, 4.7755e-01),
    6: (-4.9497, -1.144e-01, -5.5237e-02, -1.2798e-01, 8.0099e-02, 2.0643e-01, 1.5527e-01, -2.1508e-01),
    7: (0.74722, -7.34e-02, -1.4854e-01, -9.9644e-03, 1.1595e-01, 1.761e-02, -4.8623e-02, -1.5472e-02),
    8: (0.0, -1.29e-01, 9.8906e-02, 2.9235e-02, -3.9268e-02, -7.6745e-03, 1.125e-01, -1.2034e-01),
    9: (1.4324, -1.0054e-01, 8.5614e-02, 2.3355e-02, 6.5159e-03, 1.7523e-02, 1.514e-02, 9.0912e-03),
    10: (-5.8368, -3.0517e-02, -7.2127e-03, 2.3166e-02, -1.7235e-02, -1.327e-02, -2.2428e-03, 6.4117e-03),
    11: (-4.4144, 6.2091e-02, -1.9845e-02, -2.0255e-03, 8.7936e-04, 3.6177e-04, 1.0362e-04, -5.3696e-05),
    12: (-6.7459, -7.5786e-02, 1.1367e-02, 1.3241e-04, -4.7642e-05, -5.9292e-06, -1.7122e-06, 2.9654e-07),
    13: (-4.1024, -4.6513e-02, 8.7472e-03, -1.1622e-03, 4.8906e-05, 6.6146e-07, 1.2644e-08, -1.0945e-09),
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
