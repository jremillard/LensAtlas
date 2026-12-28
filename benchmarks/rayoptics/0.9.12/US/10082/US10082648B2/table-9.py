"""US10082648B2/table-9: wide-angle lens, 6 elements, 6.32 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.32 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.646, 4.13, (1.58313, 59.5)),  # 1
    (2.816, 3.19, None),
    (-11.666, 2.8, (1.8208, 42.7)),
    (-6.72, -0.45, None),
    (0.0, 4.69, None),  # 5: stop
    (28.126, 2.77, (1.55032, 75.5)),
    (-12.429, 0.05, None),
    (87.122, 1.0, (1.84666, 23.8)),
    (7.147, 3.87, (1.7725, 49.6)),
    (-24.305, 0.1, None),  # 10
    (6.397, 2.48, (1.55332, 71.7)),
    (8.146, 1.5, None),
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 1.815, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -7.7245e-04, -2.8814e-05, 9.3739e-07, -7.6441e-09),
    2: (-1.0, -1.6146e-03, -1.104e-04, 5.2617e-06, 1.581e-07),
    3: (-1.0, -2.0486e-03, -1.2186e-04, 1.1211e-06, -5.1689e-07),
    4: (-1.0, -1.1489e-03, -1.7589e-05, -3.1246e-06, 1.6193e-07),
    11: (0.0, -3.5596e-04, 2.601e-05, -1.4268e-06, 2.2585e-08),
    12: (0.0, -9.0181e-04, 6.9375e-05, -4.0724e-06, 7.9856e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
