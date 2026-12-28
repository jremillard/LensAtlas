"""US8976458B2/embodiment-2: telephoto lens, 15 elements, 146.205 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 146.205 / 2.91
HALF_FIELD = 4.2181

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.1254, 5.871, (1.84666, 23.8)),  # 1
    (160.8363, 12.9036, None),
    (56.2826, 3.9201, (1.497, 81.6)),
    (120.1215, 0.2, None),
    (38.2059, 6.7907, (1.59349, 67)),  # 5
    (763.5973, 1.6, (2.001, 29.1)),
    (32.8358, 5.6712, None),
    (44.709, 1.3, (1.7495, 35)),
    (27.641, 5.8794, (1.497, 81.6)),
    (253.4558, 2.0, None),  # 10
    (176.0529, 1.05, (1.62041, 60.3)),
    (42.8934, 17.1921, None),
    (0.0, 2.0, None),  # 13: stop
    (41.4939, 8.5455, (1.7725, 49.6)),
    (-31.117, 1.0, (1.74077, 27.8)),  # 15
    (20.9533, 2.936, None),
    (39.4873, 3.1293, (1.883, 40.8)),
    (-123.8568, 3.4283, None),
    (-53.3304, 1.2, (1.92286, 20.9)),
    (15.7977, 9.5137, (1.84666, 23.8)),  # 20
    (-22.7716, 0.8, (1.8042, 46.5)),
    (42.748, 7.2754, None),
    (-159.6171, 3.6603, (1.92286, 20.9)),
    (-32.1256, 6.4388, None),
    (-23.2987, 4.8634, (1.59349, 67)),  # 25
    (-20.7332, 39.4102, None),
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
