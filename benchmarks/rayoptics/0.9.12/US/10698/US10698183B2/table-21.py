"""US10698183B2/table-21: wide-angle lens, 7 elements, 5.8 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.8 / 1.6
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.89, 2.842, (1.77377, 47.2)),  # 1
    (3.113, 2.749, None),
    (-6.156, 0.593, (1.51742, 52.2)),
    (32.437, 2.767, (1.95375, 32.3)),
    (-11.01, -0.256, None),  # 5
    (0.0, 1.888, None),  # 6: stop
    (0.0, 1.351, None),
    (9.056, 4.0, (1.55332, 71.7)),
    (-9.419, 0.101, None),
    (-45.392, 0.8, (1.75211, 25.1)),  # 10
    (8.923, 3.594, (1.55032, 75.5)),
    (-10.431, 2.569, None),
    (11.79, 2.5, (1.58313, 59.5)),
    (18.915, 3.555, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.0, -4.97852e-04, -6.10143e-05, 3.3992e-06, -7.00278e-08, 5.46394e-10),
    2: (-1.0, -2.46736e-03, -1.05182e-04, 2.80112e-05, -1.81295e-06, 6.73457e-08),
    8: (0.0, -2.84607e-04, -1.04415e-05, 3.48782e-06, -2.76157e-07, 8.04242e-09),
    9: (0.0, 6.48133e-04, 3.42326e-06, 8.13266e-07, -7.7735e-08, 2.74876e-09),
    13: (0.0, -3.7307e-04, 1.90051e-05, -2.02388e-06, 6.90464e-08, -1.38689e-09),
    14: (0.0, -1.66424e-03, 5.52026e-05, -3.24733e-06, 9.04127e-08, -1.21105e-09),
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
