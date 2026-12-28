"""US11480774B2/example-1: camera lens, 12 elements, 82.45 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.45 / 2.06
HALF_FIELD = 14.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (114.175, 3.19, (1.60311, 60.6)),  # 1
    (2010.098, 0.5, None),
    (61.533, 3.2, (1.60311, 60.6)),
    (122.66, 6.6, None),
    (42.821, 5.01, (1.497, 81.5)),  # 5
    (272.642, 7.5, None),
    (-147.348, 1.3, (1.68893, 31.1)),
    (37.962, 4.9, None),
    (0.0, 2.86, None),  # 9: stop
    (114.201, 1.3, (1.84666, 23.8)),  # 10
    (46.967, 6.4, (1.90043, 37.4)),
    (-90.592, 2.52, None),
    (-78.073, 1.15, (1.72047, 34.7)),
    (57.128, 0.49, None),
    (86.252, 2.39, (1.804, 46.5)),  # 15
    (-333.048, 2.22, None),
    (-284.806, 2.58, (1.92286, 20.9)),
    (-51.857, 0.85, None),
    (-57.965, 0.94, (1.834, 37.2)),
    (57.965, 6.96, None),  # 20
    (52.408, 9.02, (1.83481, 42.7)),
    (-63.153, 13.69, None),
    (-34.104, 1.7, (1.84666, 23.8)),
    (-95.879, 17.6, None),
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
