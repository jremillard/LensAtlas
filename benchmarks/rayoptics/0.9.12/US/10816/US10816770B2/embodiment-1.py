"""US10816770B2/embodiment-1: miniature camera lens, 6 elements, 3.626 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.626 / 2.1
HALF_FIELD = 38.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.786, 0.215, (1.8929, 20.36)),
    (1.388, 0.035, None),
    (1.325, 0.528, (1.5445, 55.99)),
    (6.744, 0.176, None),  # 5
    (2.869, 0.22, (1.6613, 20.37)),
    (2.812, 0.344, None),
    (-4.894, 0.381, (1.713, 53.87)),
    (-2.379, 0.394, None),
    (-0.919, 0.309, (1.6713, 19.24)),  # 10
    (-1.183, 0.035, None),
    (1.813, 0.916, (1.5352, 56.09)),
    (1.301, 0.839, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.48768, -1.1112e-01, 3.2978e-02, -4.204e-02, -2.7305e-02, 4.3795e-03, 9.8945e-02, -7.4383e-02),
    3: (-3.1987, -1.6181e-01, 1.7134e-01, -5.7046e-02, -2.6804e-01, 1.2056e-01, 4.0883e-01, -3.3424e-01),
    4: (0.52705, -2.7944e-01, 3.1363e-01, -2.0416e-01, -1.5568e-01, 1.339e-01, 1.7581e-01, -1.8528e-01),
    5: (-60.0, -8.2448e-02, 5.7923e-02, -4.0175e-02, -2.7434e-02, 4.3782e-02, -3.2322e-02, 4.2499e-02),
    6: (-5.0837, -2.0016e-01, -5.1797e-02, -3.7182e-02, 1.0471e-01, 3.9246e-02, -1.0706e-01, 1.1128e-01),
    7: (-3.1124, -1.054e-01, -7.0595e-02, 6.8329e-02, 1.0029e-01, -6.5986e-02, -1.0151e-01, 1.2541e-01),
    8: (0.0, -1.0006e-01, 1.2959e-02, 2.1488e-02, -5.9854e-03, 2.8842e-03, 6.3955e-03, -2.4219e-02),
    9: (2.3771, -8.5825e-02, 4.2969e-02, 1.4555e-02, 2.0466e-03, 4.0329e-03, 1.3989e-03, -1.7201e-03),
    10: (-4.2912, -7.4365e-02, 7.8285e-03, 1.1854e-03, -2.4745e-03, -2.3687e-03, -5.4278e-04, 1.5327e-03),
    11: (-3.3208, 1.0604e-02, -2.4541e-02, 1.3603e-03, 1.2926e-03, 3.5185e-04, 9.7811e-05, -7.2986e-05),
    12: (-12.507, -1.0447e-01, 1.665e-02, 1.9788e-04, -4.4746e-05, 1.0205e-05, -3.5344e-06, -3.4049e-07),
    13: (-5.7276, -4.3785e-02, 8.6642e-03, -1.2407e-03, 6.6101e-05, -2.1275e-06, 1.852e-07, 1.67e-08),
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
