"""US11287620B2/table-42: camera lens, 20 elements, 72.08 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 72.08 / 4.5
HALF_FIELD = 16.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.809, 4.9, (1.51823, 59)),  # 1
    (0.0, 0.2, None),
    (120.285, 1.95, (1.65412, 39.7)),
    (52.0, 7.5, (1.43875, 95)),
    (654.604, 2.95, None),  # 5
    (67.375, 1.38, (1.8919, 37.1)),
    (33.851, 7.0, (1.6968, 55.5)),
    (-497.901, 2.0, None),
    (-200.377, 1.0, (1.804, 46.5)),
    (26.188, 1.4, None),  # 10
    (26.808, 2.4, (1.84666, 23.8)),
    (50.0, 16.46, None),
    (-97.764, 1.0, (1.72916, 54.1)),
    (38.712, 2.9, (1.85478, 24.8)),
    (207.147, 2.0, None),  # 15
    (-60.093, 1.0, (1.7725, 49.6)),
    (-36895.611, 27.294, None),
    (0.0, 2.0, None),  # 18: stop
    (96.048, 2.43, (1.804, 46.5)),
    (-128.585, 0.2, None),  # 20
    (47.142, 5.17, (1.53775, 74.7)),
    (-58.053, 1.2, (2.001, 29.1)),
    (-309.281, 18.502, None),
    (79.885, 1.2, (2.001, 29.1)),
    (30.245, 4.4, (1.497, 81.6)),  # 25
    (-96.418, 0.2, None),
    (47.399, 3.0, (1.83481, 42.7)),
    (154.412, 12.0, None),
    (-183.762, 2.5, (1.85478, 24.8)),
    (-27.067, 1.0, (1.804, 46.5)),  # 30
    (37.271, 7.062, None),
    (145.885, 3.4, (1.80518, 25.4)),
    (-108.356, 3.871, None),
    (-37.83, 1.2, (1.98613, 16.5)),
    (-52.287, 38.634, None),  # 35
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.998298, None),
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
