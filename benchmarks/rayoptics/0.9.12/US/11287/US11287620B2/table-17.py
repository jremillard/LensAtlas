"""US11287620B2/table-17: camera lens, 20 elements, 72.08 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 72.08 / 4.6
HALF_FIELD = 16.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.884, 5.4, (1.48749, 70.2)),  # 1
    (0.0, 0.2, None),
    (109.398, 1.95, (1.738, 32.3)),
    (58.845, 8.1, (1.53775, 74.7)),
    (1249.592, 2.95, None),  # 5
    (81.455, 5.59, (1.5941, 60.5)),
    (-121.229, 1.38, (1.90366, 31.3)),
    (-288.457, 2.0, None),
    (-322.128, 1.0, (1.755, 52.3)),
    (26.652, 1.4, None),  # 10
    (25.806, 2.4, (1.84666, 23.8)),
    (42.918, 12.709, None),
    (-58.813, 1.0, (1.61997, 63.9)),
    (-296.883, 1.3, None),
    (-187.864, 1.0, (1.804, 46.5)),  # 15
    (24.516, 4.1, (1.8, 29.9)),
    (540.867, 1.5, None),
    (-70.35, 1.0, (1.883, 40.8)),
    (-1156.493, 23.262, None),
    (0.0, 2.0, None),  # 20: stop
    (513.556, 2.93, (1.755, 52.3)),
    (-57.197, 0.2, None),
    (34.94, 5.17, (1.497, 81.6)),
    (-52.55, 1.2, (1.90366, 31.3)),
    (421.282, 21.661, None),  # 25
    (118.288, 1.2, (2.001, 29.1)),
    (39.474, 4.5, (1.48749, 70.2)),
    (-86.85, 0.2, None),
    (58.198, 2.5, (1.85883, 30)),
    (906.824, 5.059, None),  # 30
    (702.226, 2.2, (1.8081, 22.8)),
    (-52.353, 1.0, (1.6727, 32.1)),
    (59.484, 27.189, None),
    (-25.672, 1.2, (1.48749, 70.2)),
    (-39.726, 36.538, None),  # 35
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.99745, None),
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
# From surface 35, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[34:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
