"""US12405455B2/example-3: camera lens, 25 elements, 8 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 8 / 1.9
HALF_FIELD = 34.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-171.783, 2.3, (1.801, 35)),  # 1
    (360.342, 3.32, None),
    (2449.824, 2.3, (1.801, 35)),
    (93.547, 17.69, (1.497, 81.5)),
    (-127.73, 0.4, None),  # 5
    (164.755, 8.9, (1.43387, 95.1)),
    (-323.842, 6.9, None),
    (119.088, 10.53, (1.618, 63.3)),
    (-260.35, 0.15, None),
    (65.966, 5.53, (1.7725, 49.6)),  # 10
    (113.238, 0.83, None),
    (108.681, 2.33, (1.7725, 49.6)),
    (149.799, 0.8, None),
    (67.372, 0.9, (1.883, 40.8)),
    (14.158, 6.41, None),  # 15
    (-64.571, 7.14, (1.8081, 22.8)),
    (-13.488, 0.7, (1.883, 40.8)),
    (76.051, 0.2, None),
    (26.817, 2.89, (1.6668, 33)),
    (63.291, 54.59, None),  # 20
    (-43.87, 0.75, (1.7725, 49.6)),
    (30.844, 3.77, (1.69895, 30.1)),
    (-80.916, 2.22, None),
    (-28.353, 0.75, (1.7725, 49.6)),
    (-60.179, 6.51, None),  # 25
    (-122.743, 3.62, (1.63854, 55.4)),
    (-33.339, 0.15, None),
    (-178.655, 2.66, (1.51633, 64.1)),
    (-58.384, 0.99, None),
    (0.0, 1.3, None),  # 30: stop
    (84.875, 6.24, (1.51742, 52.4)),
    (-30.166, 0.9, (1.83481, 42.7)),
    (-88.784, 32.4, None),
    (82.335, 5.14, (1.497, 81.5)),
    (-52.958, 9.14, None),  # 35
    (-451.214, 1.4, (1.83403, 37.2)),
    (24.017, 5.09, (1.48749, 70.2)),
    (137.787, 0.36, None),
    (64.625, 7.1, (1.50127, 56.5)),
    (-22.356, 1.4, (1.83481, 42.7)),  # 40
    (-69.828, 3.34, None),
    (71.892, 5.2, (1.48749, 70.2)),
    (-44.146, 0.5, None),
    (-86.855, 2.1, (1.497, 81.5)),
    (-64.323, 4.0, None),  # 45
    (0.0, 33.0, (1.60859, 46.4)),
    (0.0, 13.2, (1.51633, 64.1)),
    (0.0, 7.5, None),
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
