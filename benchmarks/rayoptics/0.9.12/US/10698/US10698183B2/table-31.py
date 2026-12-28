"""US10698183B2/table-31: wide-angle lens, 7 elements, 5.8 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.8 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.049, 2.439, (1.834, 37.3)),  # 1
    (3.148, 1.697, None),
    (0.0, 0.625, None),  # 3: stop
    (-5.955, 1.0, (1.5168, 64.2)),
    (277.199, 3.615, (2.0509, 26.9)),  # 5
    (-11.665, -0.329, None),
    (0.0, 1.536, None),
    (11.211, 5.103, (1.4971, 81.6)),
    (-7.749, 0.1, None),
    (22.395, 0.8, (1.98613, 16.5)),  # 10
    (8.832, 5.278, (1.4971, 81.6)),
    (-13.696, 1.135, None),
    (11.633, 2.5, (1.8061, 40.7)),
    (13.861, 3.555, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.0, -7.45235e-06, -8.8653e-05, 4.60034e-06, -8.69499e-08, 4.66106e-10),
    2: (-1.0, -2.00355e-03, 2.76447e-05, -1.6857e-05, 5.5963e-06, -3.42047e-07),
    8: (0.0, -4.80544e-04, 1.18067e-05, -4.04222e-07, 1.26446e-08, -1.25242e-10),
    9: (0.0, 3.90951e-04, 6.28772e-06, -9.41114e-08, 1.22979e-09, 7.97578e-11),
    13: (0.0, -4.5096e-04, 1.33152e-05, -4.55111e-07, 4.11886e-10, 8.04234e-11),
    14: (0.0, -1.80547e-03, 5.19193e-05, -1.86995e-06, 3.72041e-08, -2.81109e-10),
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
