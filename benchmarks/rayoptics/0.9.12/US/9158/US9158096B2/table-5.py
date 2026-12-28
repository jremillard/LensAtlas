"""US9158096B2/table-5: telephoto lens, 10 elements, 44.77 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 44.77 / 1.8
HALF_FIELD = 6.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.356, 3.332, (1.48749, 70.4)),  # 1
    (-115.353, 1.988, None),
    (37.571, 3.958, (1.497, 81.6)),
    (187.856, 0.1, None),
    (17.235, 4.854, (1.43875, 95)),  # 5
    (76.924, 2.833, None),
    (-281.464, 1.0, (1.8, 29.9)),
    (40.358, 2.513, None),
    (19.891, 0.8, (1.83481, 42.7)),
    (9.024, 4.257, (1.6516, 58.5)),  # 10
    (-110.946, 2.0, None),
    (-219.392, 1.931, (1.84666, 23.8)),
    (-14.394, 1.0, (1.70154, 41.2)),
    (8.389, 3.255, None),
    (0.0, 1.495, None),  # 15: stop
    (75.119, 1.0, (1.834, 37.3)),
    (7.087, 3.0, (1.883, 40.8)),
    (-47.869, 7.0, None),
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 2.710369, None),  # 20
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
