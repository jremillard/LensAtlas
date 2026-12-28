"""US7924511B2/example-3: camera lens, 9 elements, 86 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 86 / 1.44
HALF_FIELD = 14.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.8417, 11.2, (1.603, 65.47)),  # 1
    (448.8233, 0.1, None),
    (44.0159, 7.6, (1.804, 46.58)),
    (67.5908, 4.64, None),
    (204.7044, 2.3, (1.6727, 32.11)),  # 5
    (28.5061, 10.7, None),
    (0.0, 13.60145, None),  # 7: stop
    (44.3052, 4.2, (1.83481, 42.72)),
    (701.4073, 2.5, None),
    (-84.1675, 1.5, (1.62004, 36.3)),  # 10
    (40.6158, 7.0, None),
    (-34.0106, 1.5, (1.6727, 32.11)),
    (-156.805, 7.6, (1.83481, 42.72)),
    (-43.4693, 0.1, None),
    (97.7847, 3.6, (1.6968, 55.52)),  # 15
    (-81.5801, 2.09728, None),
    (329.9899, 2.0, (1.7725, 49.61)),
    (780.7371, 38.120296, None),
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
