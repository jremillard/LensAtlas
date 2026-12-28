"""US10698183B2/table-26: wide-angle lens, 7 elements, 5.8 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 5.8 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.347, 2.641, (1.834, 37.3)),  # 1
    (2.856, 3.065, None),
    (-6.099, 0.623, (1.5168, 64.2)),
    (271.233, 2.8, (2.0509, 26.9)),
    (-10.807, -0.327, None),  # 5
    (0.0, 3.702, None),  # 6: stop
    (0.0, -0.45, None),
    (10.36, 3.696, (1.4971, 81.6)),
    (-10.409, 0.1, None),
    (30.509, 0.8, (1.98613, 16.5)),  # 10
    (10.406, 3.405, (1.4971, 81.6)),
    (-11.97, 2.945, None),
    (13.099, 2.5, (1.8061, 40.7)),
    (26.164, 3.555, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.0, 6.74445e-04, -1.28478e-04, 5.10609e-06, -8.99112e-08, 6.18296e-10),
    2: (-1.0, -2.07452e-03, -1.84053e-04, 2.48768e-05, -1.15022e-06, 3.7656e-08),
    8: (0.0, -3.62987e-04, -8.25603e-06, 2.16149e-06, -1.63625e-07, 4.38518e-09),
    9: (0.0, 2.98836e-04, -4.86348e-07, 4.51737e-07, -3.74857e-08, 1.02332e-09),
    13: (0.0, -2.24343e-04, 7.92834e-06, -9.21417e-07, 2.42845e-08, -5.14834e-10),
    14: (0.0, -9.4474e-04, 3.10349e-05, -2.0679e-06, 5.09236e-08, -5.82178e-10),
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
