"""US11048068B2/example-1: telephoto lens, 17 elements, 588 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 588 / 4.12
HALF_FIELD = 2.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (273.587, 14.64, (1.53172, 48.8)),  # 1
    (-1485.165, 128.46, None),
    (117.735, 17.18, (1.437, 95.1)),
    (-340.216, 3.8, (1.738, 32.3)),
    (113.761, 0.5, None),  # 5
    (87.35, 13.2, (1.43387, 95.1)),
    (556.638, 76.31, None),
    (0.0, 1.5, None),  # 8: stop
    (81.222, 13.94, (1.8081, 22.8)),
    (-94.963, 1.5, (1.90315, 29.8)),  # 10
    (67.02, 41.89, None),
    (131.816, 1.99, (1.8081, 22.8)),
    (55.592, 5.71, (1.90366, 31.3)),
    (250.974, 7.77, None),
    (69.133, 4.58, (1.85478, 24.8)),  # 15
    (-102.654, 1.62, (1.76385, 48.5)),
    (43.635, 2.75, None),
    (-106.232, 1.57, (1.91082, 35.3)),
    (154.026, 8.63, None),
    (-98.673, 3.72, (1.51633, 64.1)),  # 20
    (-35.168, 1.7, (1.59282, 68.6)),
    (-74.809, 20.26, None),
    (168.218, 7.73, (1.738, 32.3)),
    (-49.665, 1.9, (1.92286, 18.9)),
    (-94.113, 45.01, None),  # 25
    (-91.27, 2.0, (1.85025, 30.1)),
    (188.331, 2.15, None),
    (79.827, 8.02, (1.51742, 52.4)),
    (-95.869, 30.0, None),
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
