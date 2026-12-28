"""US11493730B2/example-5: camera lens, 17 elements, 24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 24 / 1.4
HALF_FIELD = 42.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.651, 2.3, (1.95375, 32.3)),  # 1
    (28.911, 5.86, None),
    (51.892, 2.0, (1.497, 81.5)),
    (25.028, 19.73, None),
    (75.177, 3.82, (1.963, 24.1)),  # 5
    (-158.59, 4.99, None),
    (129.634, 1.35, (1.58913, 61.1)),
    (38.445, 7.53, None),
    (-24.233, 1.35, (1.54814, 45.8)),
    (10583.932, 5.31, (1.816, 46.6)),  # 10
    (-30.697, 0.57, None),
    (280.77, 1.35, (1.963, 24.1)),
    (35.893, 7.05, (1.755, 52.3)),
    (-56.869, 0.5, None),
    (0.0, 8.23, None),  # 15: stop
    (54.234, 2.08, (2.001, 29.1)),
    (120.611, 0.1, None),
    (45.879, 1.83, (1.883, 40.8)),
    (74.468, 2.16, None),
    (-216.115, 1.35, (1.84666, 23.8)),  # 20
    (47.915, 1.89, None),
    (64.453, 3.87, (1.755, 52.3)),
    (-49.06, 0.1, None),
    (1270.29, 1.35, (1.84666, 23.8)),
    (34.484, 3.55, None),  # 25
    (35.823, 5.16, (1.95906, 17.5)),
    (-76.181, 0.1, None),
    (-138.49, 1.35, (1.92286, 18.9)),
    (31.557, 0.1, None),
    (31.557, 2.99, (1.43875, 94.7)),  # 30
    (83.354, 2.92, None),
    (-1220.372, 1.35, (1.58913, 61.1)),
    (5062.602, 15.79, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 5.94965e-06, 5.83946e-09, -8.69553e-12),
    32: (0.0, -2.63191e-05, -2.5678e-08, -6.41782e-11),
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
