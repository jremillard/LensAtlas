"""US11892600B2/embodiment-1: miniature camera lens, 5 elements, 3.454 mm, f/2.45. RayOptics
0.9.12.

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
EPD = 3.454 / 2.45
HALF_FIELD = 42.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.123, None),  # 1: stop
    (1.37, 0.453, (1.5444, 55.82)),
    (5.857, 0.068, None),
    (17.373, 0.211, (1.661, 20.53)),
    (3.049, 0.202, None),  # 5
    (3.754, 0.307, (1.5444, 55.82)),
    (5.552, 0.428, None),
    (-3.183, 0.352, (1.5444, 55.82)),
    (-2.119, 0.313, None),
    (1.476, 0.607, (1.5346, 55.69)),  # 10
    (1.142, 0.513, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.594, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.61318, -3.5809e-02, 3.7666e-02, 1.2305e-01, -6.4115e+00, 5.1069e+01, -1.9437e+02, 3.9118e+02, -4.0196e+02, 1.659e+02),
    3: (35.635, -2.178e-01, 1.3479e+00, -1.0872e+01, 7.5329e+01, -3.4271e+02, 9.3259e+02, -1.4787e+03, 1.2692e+03, -4.5959e+02),
    4: (-150.0, -1.8708e-01, 9.5439e-01, -8.187e-01, -7.6456e+00, 4.5273e+01, -1.5558e+02, 3.2926e+02, -3.6812e+02, 1.6323e+02),
    5: (4.012, -1.1923e-01, 3.8317e-01, 2.2527e+00, -1.8181e+01, 6.8708e+01, -1.6717e+02, 2.607e+02, -2.2951e+02, 8.5107e+01),
    6: (-59.662, -1.311e-01, -5.8805e-01, 5.1792e+00, -2.5599e+01, 7.8713e+01, -1.5249e+02, 1.7797e+02, -1.1326e+02, 3.019e+01),
    7: (8.7841, -2.1522e-01, 9.8445e-02, -8.8508e-01, 4.2592e+00, -1.1534e+01, 1.8447e+01, -1.7585e+01, 9.2626e+00, -2.0196e+00),
    8: (5.9534, -2.3263e-03, 1.0972e-01, -1.0515e+00, 2.717e+00, -3.9458e+00, 3.4914e+00, -1.844e+00, 5.34e-01, -6.1985e-02),
    9: (-0.018971, -1.183e-01, 1.6917e-01, -3.1251e-01, 4.1735e-01, -2.866e-01, 1.1843e-01, -3.6464e-02, 8.2272e-03, -8.7428e-04),
    10: (-2.3187, -3.239e-01, 1.8786e-01, -4.6985e-02, -5.2057e-03, 7.2144e-03, -2.1825e-03, 3.301e-04, -2.5574e-05, 8.0636e-07),
    11: (-3.0836, -1.7624e-01, 1.0537e-01, -4.0946e-02, 9.1405e-03, -7.0929e-04, -1.7895e-04, 5.4537e-05, -5.6785e-06, 2.1637e-07),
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
