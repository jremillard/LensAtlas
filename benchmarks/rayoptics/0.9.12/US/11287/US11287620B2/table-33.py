"""US11287620B2/table-33: camera lens, 20 elements, 72.08 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 72.08 / 4.1
HALF_FIELD = 16.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (117.757, 4.0, (1.48749, 70.2)),  # 1
    (-2773.131, 0.2, None),
    (103.049, 1.5, (1.7495, 35.3)),
    (56.571, 7.4, (1.497, 81.6)),
    (0.0, 2.95, None),  # 5
    (68.207, 1.2, (1.90043, 37.4)),
    (38.0, 7.5, (1.58313, 59.4)),
    (-280.407, 2.0, None),
    (-209.874, 1.2, (1.7725, 49.6)),
    (26.762, 2.0, None),  # 10
    (27.082, 2.0, (1.84666, 23.8)),
    (45.797, 16.46, None),
    (-55.344, 1.2, (1.755, 52.3)),
    (50.834, 3.66, (1.85478, 24.8)),
    (-300.0, 1.82, None),  # 15
    (-43.73, 1.2, (1.62299, 58.2)),
    (-40130.232, 21.84, None),
    (0.0, 1.0, None),  # 18: stop
    (111.055, 4.307, (1.883, 40.8)),
    (-80.378, 0.2, None),  # 20
    (41.051, 5.891, (1.48749, 70.2)),
    (-47.843, 1.2, (2.001, 29.1)),
    (-418.179, 3.821, None),
    (47.946, 5.07, (1.59282, 68.6)),
    (-92.822, 1.0, (1.90366, 31.3)),  # 25
    (37.216, 0.3, None),
    (32.262, 5.943, (1.61405, 55)),
    (-84.092, 5.0, None),
    (635.248, 3.0, (1.85025, 30)),
    (-25.936, 1.0, (1.804, 46.5)),  # 30
    (41.076, 9.946, None),
    (75.873, 3.127, (1.83481, 42.7)),
    (-194.544, 9.066, None),
    (-21.491, 1.2, (1.734, 51.5)),
    (-36.089, 45.636, None),  # 35
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 1.002888, None),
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
