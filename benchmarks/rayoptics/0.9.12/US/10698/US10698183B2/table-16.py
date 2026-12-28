"""US10698183B2/table-16: wide-angle lens, 7 elements, 5.218 mm, f/1.46. RayOptics 0.9.12.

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
EPD = 5.218 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.891, 2.028, (1.80139, 45.5)),  # 1
    (3.308, 2.593, None),
    (-6.264, 2.731, (1.95375, 32.3)),
    (-8.835, -0.325, None),
    (0.0, 1.761, None),  # 5: stop
    (33.601, 4.741, (1.91082, 35.3)),
    (-20.878, 1.988, None),
    (0.0, 0.335, None),
    (9.588, 4.003, (1.4971, 81.6)),
    (-13.99, 0.105, None),  # 10
    (262.809, 0.632, (1.84666, 23.8)),
    (7.735, 3.674, (1.4971, 81.6)),
    (-14.486, -0.5, None),
    (0.0, 2.22, None),
    (9.173, 2.519, (1.58313, 59.5)),  # 15
    (13.045, 3.813, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0805, -2.17353e-03, 8.6624e-06, 2.08794e-06, -8.0841e-08, 1.01806e-09),
    2: (-0.8692, -2.44249e-03, -1.25315e-05, 2.02207e-05, -1.61188e-06, 6.86824e-08),
    9: (0.0, -5.81662e-05, -8.54969e-06, 1.38246e-06, -6.21286e-08, 1.20294e-09),
    10: (0.0, 4.27312e-04, -3.19596e-06, 1.00664e-06, -4.35215e-08, 9.66803e-10),
    15: (0.0, -4.99928e-04, -1.83522e-06, 1.49723e-07, -7.0203e-09, 1.28914e-10),
    16: (0.0, -1.33728e-03, 1.02292e-05, -5.11577e-07, 2.26827e-08, -3.03228e-10),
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
