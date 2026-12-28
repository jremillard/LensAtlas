"""US11175481B2/embodiment-3: miniature camera lens, 6 elements, 3.483 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.483 / 2.2
HALF_FIELD = 40.295

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.695, 0.235, (1.671, 19.243)),
    (1.144, 0.085, None),
    (1.414, 0.27, (1.545, 55.987)),
    (2.502, 0.185, None),  # 5
    (1.689, 0.392, (1.564, 60.667)),
    (3.509, 0.383, None),
    (17.109, 0.417, (1.535, 56.093)),
    (-2.615, 0.58, None),
    (-0.82, 0.232, (1.722, 29.243)),  # 10
    (-1.106, 0.03, None),
    (1.532, 0.725, (1.535, 56.093)),
    (1.221, 0.857, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.5298, -1.2465e-01, 1.1752e-01, -5.3174e-02, -1.0346e-02, 5.1993e-02, 7.003e-02, -1.2098e-01),
    3: (-2.8152, -1.4335e-01, 2.3418e-01, 1.3447e-02, -2.3449e-01, 2.1897e-01, 6.0434e-01, -9.4455e-01),
    4: (-0.0081769, -3.6555e-01, 4.238e-01, -1.9765e-01, -6.7972e-02, 2.7885e-01, 2.4717e-01, -6.7397e-01),
    5: (-38.565, -1.5621e-02, 6.381e-02, 1.5838e-01, 2.1724e-01, -2.587e-01, -7.5589e-01, 9.6246e-01),
    6: (-2.5372, -1.6214e-01, 1.8743e-01, -4.6084e-02, -2.693e-02, 1.1037e-02, -1.324e-01, 7.7891e-02),
    7: (-11.296, -1.1318e-01, -4.8694e-02, -5.2381e-03, 3.8172e-02, -4.2322e-02, -9.1777e-02, 5.2959e-02),
    8: (117.41, -8.901e-02, -3.7033e-03, -5.0373e-02, -4.6949e-02, 3.3674e-02, 6.3288e-02, -1.2861e-02),
    9: (2.3395, -7.964e-02, 1.2158e-02, 2.7027e-03, -3.5664e-02, 1.9214e-03, 2.2314e-02, 3.207e-02),
    10: (-3.6104, -8.7625e-02, -1.7054e-02, -2.3064e-02, 4.3348e-03, 5.6969e-03, -1.0355e-03, 4.9372e-04),
    11: (-3.7908, 2.4242e-02, -1.8963e-02, 4.1681e-03, 1.3831e-03, 4.4175e-04, 3.2199e-04, -2.1733e-04),
    12: (-8.3967, -9.5339e-02, 1.7795e-02, 2.7632e-04, -7.3922e-05, -1.8988e-05, -1.4851e-05, 2.5623e-06),
    13: (-4.628, -5.403e-02, 1.1368e-02, -1.8204e-03, 1.0765e-04, 3.9725e-06, 2.6463e-07, -1.3963e-07),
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
