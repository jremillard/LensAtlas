"""US11150466B2/example-1: telephoto lens, 17 elements, 392 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392 / 2.88
HALF_FIELD = 3.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (165.519, 16.15, (1.618, 63.4)),  # 1
    (1237.782, 99.07, None),
    (91.53, 18.28, (1.437, 95.1)),
    (-205.819, 2.0, (1.6134, 44.27)),
    (62.066, 1.93, None),  # 5
    (57.229, 11.51, (1.437, 95.1)),
    (150.871, 26.68, None),
    (69.632, 4.2, (1.79952, 42.22)),
    (36.781, 11.9, (1.437, 95.1)),
    (122.301, 38.11, None),  # 10
    (-280.484, 2.4, (1.72916, 54.68)),
    (56.242, 4.3, (1.89286, 20.36)),
    (120.046, 5.0, None),
    (0.0, 28.83, None),  # 14: stop
    (58.292, 2.4, (1.72, 43.69)),  # 15
    (38.857, 8.11, (1.53775, 74.7)),
    (-154.955, 4.91, None),
    (62.73, 5.16, (1.883, 40.76)),
    (-232.969, 1.8, (1.59522, 67.74)),
    (32.442, 5.37, None),  # 20
    (-96.657, 1.8, (1.53775, 74.7)),
    (70.777, 6.93, None),
    (87.618, 10.28, (1.78472, 25.68)),
    (-29.266, 2.2, (1.89286, 20.36)),
    (-62.544, 10.4, None),  # 25
    (-48.695, 2.2, (1.89286, 20.36)),
    (111.184, 6.65, None),
    (58.701, 8.79, (1.58144, 40.75)),
    (-117.297, 32.79, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
