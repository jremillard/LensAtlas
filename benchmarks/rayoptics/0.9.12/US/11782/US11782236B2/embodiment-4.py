"""US11782236B2/embodiment-4: wide-angle lens, 6 elements, 3.491 mm, f/1.74. RayOptics 0.9.12.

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
EPD = 3.491 / 1.74
HALF_FIELD = 48.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.069, None),  # 1: stop
    (-5.347, 0.279, (1.5444, 55.82)),
    (-9.474, 0.608, None),
    (2.415, 0.478, (1.5444, 55.82)),
    (15.074, 0.376, None),  # 5
    (-92.261, 0.586, (1.5444, 55.82)),
    (-3.196, 0.073, None),
    (-1030.3, 0.327, (1.661, 20.53)),
    (5.177, 0.295, None),
    (-5.018, 1.535, (1.5444, 55.23)),  # 10
    (-1.0, 0.103, None),
    (3.429, 0.554, (1.5385, 56.11)),
    (0.788, 0.76, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.414, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-46.975, 7.905e-02, -1.6367e-02, 3.8563e-03, 2.7635e-03, -4.4525e-03, 3.0929e-03, -1.1869e-03, 2.4691e-04, -2.2041e-05),
    3: (39.165, 1.5306e-01, -5.5643e-02, 7.3401e-02, -9.1097e-02, 9.8586e-02, -7.4361e-02, 3.757e-02, -1.1267e-02, 1.5718e-03),
    4: (-1.7367, 3.7172e-02, -3.3955e-02, 9.5735e-02, -2.184e-01, 3.0009e-01, -2.4082e-01, 1.0206e-01, -1.6946e-02, -1.9666e-04),
    5: (-96.836, -1.8398e-02, -4.7328e-03, -3.6798e-02, 1.0221e-01, -1.5837e-01, 1.4128e-01, -6.1433e-02, 4.5189e-03, 4.1025e-03),
    6: (99.0, -1.9709e-02, -5.5459e-03, -1.0924e-01, 3.6133e-01, -6.8518e-01, 7.8057e-01, -5.2706e-01, 1.9243e-01, -2.862e-02),
    7: (2.2232, -8.6469e-02, 7.6194e-02, -1.3264e-01, 5.4521e-02, 1.6537e-01, -3.0201e-01, 2.2863e-01, -8.6565e-02, 1.3526e-02),
    8: (98.996, -1.8506e-01, 1.0372e-01, -2.0613e-01, 1.9668e-01, -6.3696e-02, -3.3873e-02, 3.4774e-02, -8.0735e-03, 0.0),
    9: (7.4779, -1.079e-01, 4.5351e-02, -4.141e-02, 1.7766e-03, 4.8637e-02, -5.9137e-02, 3.5684e-02, -1.1177e-02, 1.4353e-03),
    10: (-31.164, -4.5205e-02, 7.1549e-03, 2.4448e-03, 1.4043e-02, -4.3359e-02, 4.5905e-02, -2.2107e-02, 4.9661e-03, -4.2058e-04),
    11: (-3.5096, -1.1164e-01, 1.3377e-01, -1.7414e-01, 1.563e-01, -9.0367e-02, 3.2961e-02, -7.1932e-03, 8.501e-04, -4.1737e-05),
    12: (-99.0, -5.8993e-02, -4.3458e-03, 1.8954e-02, -1.3238e-02, 5.155e-03, -1.2163e-03, 1.7184e-04, -1.3324e-05, 4.3417e-07),
    13: (-4.1634, -6.0404e-02, 2.8332e-02, -1.03e-02, 2.6099e-03, -4.518e-04, 5.1955e-05, -3.7865e-06, 1.5802e-07, -2.8732e-09),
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
