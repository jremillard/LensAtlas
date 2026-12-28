"""US9519124B2/example-2: telephoto lens, 18 elements, 293.996 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 293.996 / 4.1
HALF_FIELD = 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (191.955, 5.2, (1.48749, 70.23)),  # 1
    (917.171, 8.0, None),
    (65.708, 11.2, (1.48749, 70.23)),
    (645.369, 2.0, (1.762, 40.1)),
    (233.489, 33.376, None),  # 5
    (68.978, 2.0, (1.8044, 39.59)),
    (37.317, 9.4, (1.43875, 94.93)),
    (242.015, 2.323, None),
    (40.4, 8.6, (1.43875, 94.93)),
    (-185.461, 2.0, (1.7725, 49.6)),  # 10
    (49.376, 7.291, None),
    (0.0, 3.0, None),  # 12: stop
    (98.106, 4.0, (1.8081, 22.76)),
    (1031.019, 17.758, None),
    (154.804, 2.6, (1.80518, 25.42)),  # 15
    (-139.36, 0.1, None),
    (-139.36, 1.5, (1.755, 52.32)),
    (28.243, 19.889, None),
    (30.165, 1.0, (1.84666, 23.78)),
    (18.508, 4.9, (1.53996, 59.46)),  # 20
    (-121.485, 3.0, None),
    (198.48, 3.0, (1.84666, 23.78)),
    (-185.101, 0.1, None),
    (-185.101, 0.9, (1.7725, 49.6)),
    (24.785, 4.7, None),  # 25
    (-35.23, 0.8, (1.72916, 54.68)),
    (527.966, 4.702, None),
    (51.272, 6.2, (1.6398, 34.46)),
    (-38.027, 1.0, None),
    (123.48, 7.0, (1.53172, 48.84)),  # 30
    (-38.505, 1.5, (1.85026, 32.27)),
    (-171.204, 33.413639, None),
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
