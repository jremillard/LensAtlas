"""US10281735B2/embodiment-1: camera lens, 7 elements, 52.13 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 52.13 / 1.45
HALF_FIELD = 22.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 1.0, None),
    (52.473, 5.5, (1.7725, 49.6)),
    (435.079, 1.2, None),
    (26.238, 5.0, (1.83481, 42.7)),  # 5
    (43.542, 1.2, None),
    (73.396, 2.0, (1.64769, 33.8)),
    (17.407, 9.0, None),
    (0.0, 7.5, None),  # 9: stop
    (-18.407, 2.0, (1.80518, 25.4)),  # 10
    (-1040.592, 6.5, (1.757, 47.8)),
    (-27.092, 0.2, None),
    (-161.527, 4.5, (1.883, 40.8)),
    (-34.946, 0.2, None),
    (86.504, 3.0, (1.804, 46.6)),  # 15
    (279.227, 37.71, None),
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
