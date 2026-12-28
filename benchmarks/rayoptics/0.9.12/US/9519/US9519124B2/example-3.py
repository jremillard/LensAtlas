"""US9519124B2/example-3: telephoto lens, 16 elements, 293.995 mm, f/4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 293.995 / 4.09
HALF_FIELD = 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.359, 11.0, (1.56384, 60.67)),  # 1
    (496.674, 2.0, (1.804, 46.57)),
    (230.397, 45.646, None),
    (80.537, 2.0, (1.8044, 39.59)),
    (46.639, 10.0, (1.43875, 94.93)),  # 5
    (-6216.208, 1.0, None),
    (48.292, 10.2, (1.43875, 94.93)),
    (-125.888, 2.0, (1.7725, 49.6)),
    (77.753, 7.28, None),
    (124.265, 3.3, (1.80518, 25.42)),  # 10
    (381.882, 18.441, None),
    (0.0, 11.453, None),  # 12: stop
    (416.644, 2.6, (1.834, 37.16)),
    (-108.782, 0.1, None),
    (-108.782, 0.9, (1.755, 52.32)),  # 15
    (32.799, 21.439, None),
    (34.015, 1.0, (1.84666, 23.78)),
    (26.729, 5.5, (1.48749, 70.23)),
    (-122.308, 4.3, None),
    (127.546, 3.6, (1.84666, 23.78)),  # 20
    (-41.985, 0.1, None),
    (-41.985, 0.9, (1.7725, 49.6)),
    (24.3, 4.242, None),
    (-56.817, 0.8, (1.762, 40.1)),
    (133.001, 3.3, None),  # 25
    (64.75, 5.5, (1.59522, 67.74)),
    (-68.082, 1.78, None),
    (40.392, 5.0, (1.64, 60.08)),
    (118.421, 43.203973, None),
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
