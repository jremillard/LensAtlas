"""US9405108B2/example-2: camera lens, 15 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 31.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.7579, 4.344, (1.62299, 58.16)),  # 1
    (467.3392, 0.053, None),
    (33.115, 1.076, (1.618, 63.33)),
    (16.2843, 6.223, None),
    (-96.8726, 0.861, (1.8, 29.84)),  # 5
    (29.3536, 12.664, None),
    (-94.9873, 2.153, (1.618, 63.33)),
    (44.2696, 6.331, None),
    (-80.5721, 1.728, (1.618, 63.33)),
    (42.6826, 4.694, (1.53172, 48.84)),  # 10
    (-25.0831, 18.299, None),
    (27.2603, 2.418, (1.62004, 36.26)),
    (383.5231, 0.0, None),
    (25.6143, 0.807, (1.497, 81.54)),
    (17.5732, 29.989, None),  # 15
    (0.0, 7.399, None),  # 16: stop
    (161.0274, 3.875, (1.497, 81.54)),
    (-14.719, 0.054, None),
    (-14.7218, 0.538, (1.7725, 49.6)),
    (-21.1206, 0.269, None),  # 20
    (26.7946, 0.538, (1.62004, 36.26)),
    (17.175, 3.28, None),
    (-12.6915, 0.935, (1.7725, 49.6)),
    (28.6702, 4.026, (1.497, 81.54)),
    (-20.9505, 0.0, None),  # 25
    (78.4969, 5.248, (1.497, 81.54)),
    (-17.114, 0.27, None),
    (36.5091, 3.039, (1.497, 81.54)),
    (-110.3778, 9.687, None),
    (0.0, 37.668, (1.51633, 64.14)),  # 30
    (0.0, 1.614, (1.50847, 61.19)),
    (0.0, 0.005031, None),
]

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
