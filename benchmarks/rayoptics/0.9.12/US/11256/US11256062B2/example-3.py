"""US11256062B2/example-3: camera lens, 14 elements, 95.36 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 95.36 / 2.92
HALF_FIELD = 12.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (90.562, 5.96, (1.61997, 63.9)),  # 1
    (-108.83, 0.5, None),
    (51.135, 4.21, (1.59282, 68.6)),
    (524.98, 1.35, None),
    (-119.027, 1.2, (2.00069, 25.5)),  # 5
    (180.43, 1.5, None),
    (76.44, 2.82, (1.59282, 68.6)),
    (-2773.639, 1.56, None),
    (645.509, 1.0, (1.95375, 32.3)),
    (49.544, 2.04, None),  # 10
    (-413.41, 1.0, (2.001, 29.1)),
    (30.426, 4.22, (1.95906, 17.5)),
    (518.367, 29.38, None),
    (0.0, 0.75, None),  # 14: stop
    (123.605, 3.65, (1.883, 40.8)),  # 15
    (-76.877, 0.2, None),
    (64.331, 5.67, (1.67003, 47.2)),
    (-38.033, 1.1, (1.95906, 17.5)),
    (-90.082, 2.21, None),
    (-107.861, 4.72, (1.95906, 17.5)),  # 20
    (-33.963, 1.5, (1.72825, 28.5)),
    (54.658, 27.03, None),
    (-27.65, 1.5, (1.883, 40.8)),
    (-1214.212, 0.15, None),
    (106.154, 4.1, (1.53172, 48.8)),  # 25
    (-81.52, 15.84, None),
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
