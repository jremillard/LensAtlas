"""US9507125B2/example-1: miniature camera lens, 7 elements, 7.51 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 7.51 / 2.6
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.924, 0.468, (1.5438, 55.57)),  # 1
    (7.251, 0.256, None),
    (0.0, -0.06, None),  # 3: stop
    (8.01, 0.485, (1.5438, 55.57)),
    (-48.281, 0.018, None),  # 5
    (4.641, 0.422, (1.6349, 23.97)),
    (2.652, 0.353, None),
    (11.635, 0.68, (1.5438, 55.57)),
    (-7.596, 0.921, None),
    (-2.398, 1.584, (1.5438, 55.57)),  # 10
    (-2.515, 0.019, None),
    (6.401, 1.287, (1.5438, 55.57)),
    (5.113, 0.955, None),
    (-85.8141, 1.051, (1.6142, 25.58)),
    (6.9862, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.985, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.681e-03, -1.125e-03, -2.547e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -5.084e-03, -3.401e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 3.301e-03, -3.268e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 3.772e-03, -2.025e-03, -1.292e-03, 3.58e-04, 0.0, 0.0, 0.0),
    6: (-22.98, -6.425e-03, -9.035e-04, -3.708e-05, 1.654e-04, 0.0, 0.0, 0.0),
    7: (-6.498, -2.244e-03, 7.244e-04, 1.491e-04, -4.066e-05, 2.608e-05, -3.572e-06, 0.0),
    8: (0.0, 1.934e-03, 8.028e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 6.539e-03, 2.18e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.499e-02, -2.367e-05, 1.447e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.9155, -3.441e-04, 1.65e-04, -5.051e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.147e-02, 1.505e-04, -1.898e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -8.992e-03, -2.031e-05, 6.071e-06, -3.533e-07, 0.0, 0.0, 0.0),
    14: (0.0, -7.734e-03, 2.167e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.09e-02, 4.282e-04, -5.608e-06, -2.129e-07, 5.359e-09, 1.491e-10, -4.371e-12),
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
