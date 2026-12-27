"""US11668900B2/embodiment-3: wide-angle lens, 5 elements, 1.941 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 1.941 / 2.45
HALF_FIELD = 52.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.015, None),  # 1: stop
    (2.124, 0.304, (1.5444, 55.82)),
    (11.024, 0.088, None),
    (-2.06, 0.238, (1.5444, 55.82)),
    (-1.04, 0.03, None),  # 5
    (3.005, 0.23, (1.67, 19.39)),
    (2.237, 0.286, None),
    (-0.865, 0.605, (1.5346, 55.69)),
    (-0.54, 0.083, None),
    (3.488, 0.477, (1.67, 19.39)),  # 10
    (0.969, 0.478, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.7725, -3.9781e-01, 1.9884e+01, -7.9884e+02, 1.8043e+04, -2.4957e+05, 2.1435e+06, -1.1154e+07, 3.2191e+07, -3.9536e+07),
    3: (-50.926, -4.4269e-01, -6.6365e+00, 7.6844e+01, -7.8671e+02, 2.7931e+03, 1.8423e+04, -2.126e+05, 7.1719e+05, -8.1251e+05),
    4: (0.59328, -8.9221e-01, 2.3633e+01, -7.3921e+02, 1.2252e+04, -1.2674e+05, 8.2895e+05, -3.2929e+06, 7.1754e+06, -6.5237e+06),
    5: (-8.6742, -2.2277e+00, 2.1669e+01, -2.0659e+02, 1.3854e+03, -6.7334e+03, 2.7293e+04, -8.3059e+04, 1.4756e+05, -1.0822e+05),
    6: (13.409, -1.8792e+00, 1.9757e+01, -1.9978e+02, 1.3213e+03, -5.841e+03, 1.7226e+04, -3.246e+04, 3.4986e+04, -1.6214e+04),
    7: (1.8251, -8.3793e-01, 4.3158e+00, -2.3118e+01, 8.3597e+01, -1.9759e+02, 3.0719e+02, -3.0827e+02, 1.8058e+02, -4.6659e+01),
    8: (-0.21798, -3.1677e-01, 4.8293e+00, -3.1308e+01, 1.6647e+02, -5.3513e+02, 1.0524e+03, -1.2587e+03, 8.4212e+02, -2.4116e+02),
    9: (-2.6067, -6.7225e-01, 3.7624e+00, -3.0674e+01, 1.3983e+02, -3.8268e+02, 6.5241e+02, -6.7614e+02, 3.8881e+02, -9.4779e+01),
    10: (-98.853, 7.3963e-01, -3.0988e+00, 6.42e+00, -8.432e+00, 7.0081e+00, -3.4856e+00, 8.8957e-01, -6.1328e-02, -9.8967e-03),
    11: (-7.6949, 1.9827e-01, -8.639e-01, 1.3959e+00, -1.3666e+00, 8.5967e-01, -3.4692e-01, 8.6386e-02, -1.2058e-02, 7.2105e-04),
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
