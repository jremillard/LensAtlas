"""US10830995B2/embodiment-1: miniature camera lens, 6 elements, 3.817 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.817 / 2.1
HALF_FIELD = 37.935

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.1069, 0.23, (1.6713, 19.24)),
    (1.5829, 0.03, None),
    (1.6549, 0.613, (1.5445, 55.99)),
    (-14.1455, 0.623, None),  # 5
    (-6.7702, 0.3, (1.7225, 29.23)),
    (36.848, 0.204, None),
    (-2.5943, 0.655, (1.5449, 55.93)),
    (-1.6664, 0.03, None),
    (3.6257, 0.499, (1.5352, 56.09)),  # 10
    (-9.3083, 0.711, None),
    (-1.7098, 0.229, (1.5352, 56.09)),
    (4.7547, 0.14, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2859, -4.6739e-02, -5.7521e-03, -3.7754e-03, -1.1997e-01, 2.459e-01, -2.0517e-01, 6.4668e-02),
    3: (-2.8121, -1.1684e-02, 1.6564e-02, -2.3235e-01, 3.8395e-01, -3.5963e-01, 1.8014e-01, -3.5358e-02),
    4: (-4.3427, 1.0237e-01, 6.3816e-03, -1.2275e-01, 1.7617e-01, -7.0255e-02, -1.71e-02, 1.3981e-02),
    5: (-14.58, -3.33e-02, -1.009e-04, 9.3076e-02, -2.0321e-01, 3.1903e-01, -2.4458e-01, 6.6546e-02),
    6: (29.897, -2.0257e-01, -1.1395e-02, 8.0111e-02, -3.1368e-02, -2.1394e-02, 3.3842e-02, -2.2276e-02),
    7: (100.21, -1.3529e-01, 1.8896e-02, 2.0706e-02, 3.0133e-03, 5.5876e-04, -4.7989e-03, 1.8027e-03),
    8: (2.644, 1.13e-01, -6.5424e-02, 1.3411e-02, 9.2159e-03, -7.7795e-04, -2.8028e-03, 1.6947e-03),
    9: (-3.6523, -8.7875e-02, 2.336e-02, -4.4853e-03, -2.3399e-03, -7.6611e-04, 4.3213e-05, 2.8132e-04),
    10: (0.90917, -5.8181e-02, 6.2167e-03, -3.5551e-03, -7.6797e-04, 1.5893e-04, 8.1382e-05, -1.3612e-05),
    11: (21.528, 6.863e-03, -1.0278e-02, 2.5951e-04, 2.3886e-04, 4.0316e-05, 5.341e-06, -6.7887e-07),
    12: (-2.5914, -4.7619e-02, 8.3659e-03, 1.2824e-03, -1.0132e-04, -3.7612e-05, -4.5513e-06, 1.1468e-06),
    13: (-0.33706, -5.5743e-02, 1.3957e-02, -1.9074e-03, 3.3319e-05, 9.0966e-06, 5.0381e-07, -1.2573e-07),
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
