"""US9297984B2/example-3: telephoto lens, 18 elements, 294.032 mm, f/4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 294.032 / 4.09
HALF_FIELD = 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (211.537, 5.2, (1.48749, 70.23)),  # 1
    (2910.618, 18.098, None),
    (65.0, 11.0, (1.48749, 70.23)),
    (588.917, 2.0, (1.7725, 49.6)),
    (212.141, 31.5, None),  # 5
    (69.815, 2.0, (1.8044, 39.59)),
    (37.924, 9.2, (1.43875, 94.93)),
    (434.246, 1.711, None),
    (0.0, 0.1, None),
    (43.603, 8.5, (1.43875, 94.93)),  # 10
    (-161.049, 2.0, (1.7725, 49.6)),
    (55.257, 2.0, None),
    (0.0, 9.352, None),
    (307.448, 3.0, (1.8081, 22.76)),
    (-274.895, 10.557, None),  # 15
    (0.0, 8.545, None),  # 16: stop
    (280.313, 2.6, (1.834, 37.16)),
    (-65.868, 0.1, None),
    (-65.868, 0.9, (1.755, 52.32)),
    (30.383, 21.268, None),  # 20
    (26.08, 1.0, (1.84666, 23.78)),
    (19.668, 4.9, (1.53996, 59.46)),
    (168.839, 0.1, None),
    (0.0, 4.218, None),
    (97.746, 3.3, (1.84666, 23.78)),  # 25
    (-40.187, 0.1, None),
    (-40.187, 0.9, (1.7725, 49.6)),
    (22.475, 3.722, None),
    (-33.295, 0.8, (1.72916, 54.68)),
    (241.876, 5.718, None),  # 30
    (52.47, 5.5, (1.6398, 34.46)),
    (-54.148, 3.779, None),
    (57.978, 7.0, (1.53172, 48.84)),
    (-31.015, 1.5, (1.92286, 18.9)),
    (-71.45, 36.300854, None),  # 35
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
