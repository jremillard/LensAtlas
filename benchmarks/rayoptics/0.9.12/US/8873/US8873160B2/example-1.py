"""US8873160B2/example-1: telephoto lens, 13 elements, 72.23 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 72.23 / 2.88
HALF_FIELD = 8.615

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (221.925, 4.5, (1.65262, 40.21)),  # 1
    (-56.848, 0.1, None),
    (57.542, 3.59, (1.64755, 57.96)),
    (-418.348, 1.3, None),
    (-60.491, 1.6, (1.84624, 23.79)),  # 5
    (356.42, 0.1, None),
    (32.467, 4.06, (1.49184, 69.73)),
    (-230.963, 4.95, None),
    (-125.899, 1.2, (1.70704, 55.47)),
    (20.165, 3.02, None),  # 10
    (-50.372, 1.2, (1.65856, 32)),
    (18.484, 3.07, (1.8419, 25.4)),
    (-99.983, 12.44, None),
    (0.0, 8.0, None),  # 14: stop
    (84.248, 2.96, (1.59429, 60.87)),  # 15
    (-35.357, 0.1, None),
    (35.942, 4.0, (1.66755, 57.05)),
    (-22.599, 1.2, (1.84666, 23.78)),
    (-263.159, 0.14, None),
    (112.142, 1.2, (1.72763, 54.75)),  # 20
    (18.598, 19.57, None),
    (-25.0, 1.2, (1.48826, 70.17)),
    (40.0, 4.5, (1.87378, 34.67)),
    (-36.507, 16.58, None),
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
