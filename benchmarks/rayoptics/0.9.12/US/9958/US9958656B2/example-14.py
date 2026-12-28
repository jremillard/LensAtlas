"""US9958656B2/example-14: wide-angle lens, 18 elements, 7.14 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 7.14 / 2.88
HALF_FIELD = 57.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.362, 2.7, (1.72916, 54.68)),  # 1
    (23.0, 5.579, None),
    (18.657, 3.0, (1.6935, 53.18)),
    (8.746, 7.312, None),
    (25.098, 1.5, (1.83481, 42.73)),  # 5
    (13.5, 8.125, None),
    (-32.995, 1.15, (1.437, 95.1)),
    (38.632, 0.15, None),
    (28.275, 4.956, (1.883, 40.76)),
    (-193.097, 21.767, None),  # 10
    (31.624, 0.7, (1.91082, 35.25)),
    (12.969, 3.594, (1.64769, 33.79)),
    (-133.506, 1.889, None),
    (0.0, 4.271, None),  # 14: stop
    (101.29, 2.592, (1.603, 65.44)),  # 15
    (-23.885, 0.15, None),
    (-48.621, 0.7, (1.90366, 31.32)),
    (37.619, 0.1, None),
    (30.861, 2.0, (1.8081, 22.76)),
    (-579.945, 0.484, None),  # 20
    (-68.856, 0.764, (1.91082, 35.25)),
    (43.33, 3.713, None),
    (15.72, 2.968, (1.55332, 71.68)),
    (120.947, 0.711, None),
    (18.07, 1.0, (1.788, 47.37)),  # 25
    (10.3, 4.564, (1.497, 81.61)),
    (60.64, 0.257, None),
    (23.341, 4.348, (1.437, 95.1)),
    (-16.478, 0.481, None),
    (-43.048, 1.245, (1.6935, 53.21)),  # 30
    (17.204, 4.243, (1.437, 95.1)),
    (-17.826, 0.0, None),
    (-17.826, 1.0, (1.58313, 59.38)),
    (-61.648, 16.07, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.7542, -3.0409e-05, 1.3575e-07, -5.0553e-10, 1.0318e-12, -9.4843e-16),
    4: (-0.8734, -1.4228e-05, 2.2343e-07, -1.4788e-09, 5.7129e-12, -2.2319e-14),
    23: (0.0, 2.7188e-06, 1.9412e-07, 1.2265e-09, 3.5889e-11, -4.4041e-14),
    24: (0.0, 5.5623e-05, 3.5115e-07, 2.6658e-09, 4.0641e-11, 0.0),
    34: (0.0, 1.1607e-04, 5.7905e-07, -3.1882e-09, 9.8985e-11, -7.9302e-13),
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
