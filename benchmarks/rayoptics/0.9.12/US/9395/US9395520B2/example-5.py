"""US9395520B2/example-5: telephoto lens, 15 elements, 295.915 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 295.915 / 4.1
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (192.006, 5.529, (1.48749, 70.23)),  # 1
    (-759.266, 0.479, None),
    (75.914, 11.157, (1.43875, 94.93)),
    (-749.613, 0.849, None),
    (-1141.99, 1.958, (1.883, 40.76)),  # 5
    (393.624, 18.621, None),
    (69.365, 1.968, (1.83481, 42.71)),
    (43.544, 9.367, (1.497, 81.54)),
    (346.336, 20.517, None),
    (-251.866, 3.284, (1.74077, 27.79)),  # 10
    (-72.652, 1.902, (1.65412, 39.68)),
    (309.545, 8.777, None),
    (0.0, 7.438, None),  # 13: stop
    (98.462, 1.092, (1.6779, 50.72)),
    (29.008, 0.0, None),  # 15
    (29.008, 5.718, (1.51633, 64.14)),
    (-311.324, 2.105, None),
    (252.739, 0.979, (1.67003, 47.23)),
    (22.588, 0.0, None),
    (22.588, 2.505, (1.76182, 26.52)),  # 20
    (33.442, 24.852, None),
    (72.342, 0.944, (1.70154, 41.24)),
    (24.365, 2.571, (1.72825, 28.46)),
    (42.042, 36.154, None),
    (624.538, 6.081, (1.85026, 32.27)),  # 25
    (-45.882, 1.142, (1.8081, 22.76)),
    (-117.152, 26.613623, None),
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
