"""US10429609B2/embodiment-2: telephoto lens, 16 elements, 292.46 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 292.46 / 2.9
HALF_FIELD = 4.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (99.464, 14.87, (1.5927, 35.3)),  # 1
    (456.909, 64.58, None),
    (80.681, 11.9, (1.43387, 95.1)),
    (-167.967, 0.15, None),
    (-166.869, 2.3, (1.85478, 24.8)),  # 5
    (51.072, 0.15, None),
    (50.726, 11.6, (1.43387, 95.1)),
    (-770.506, 10.68, None),
    (59.715, 3.81, (1.89286, 20.4)),
    (74.063, 8.36, None),  # 10
    (58.185, 2.0, (1.65412, 39.7)),
    (45.596, 1.04, None),
    (51.918, 6.42, (1.90366, 31.3)),
    (206.154, 3.0, None),
    (0.0, 2.91, None),  # 15: stop
    (2015.159, 1.9, (1.91082, 35.3)),
    (32.641, 3.5, (1.84666, 23.8)),
    (43.038, 17.66, None),
    (64.61, 5.62, (1.497, 81.5)),
    (-78.046, 1.0, None),  # 20
    (469.814, 3.84, (1.85478, 24.8)),
    (-64.21, 1.5, (1.60311, 60.6)),
    (33.512, 7.59, None),
    (-47.827, 1.5, (1.60311, 60.6)),
    (93.98, 2.8, None),  # 25
    (77.014, 6.4, (1.59551, 39.2)),
    (-82.425, 0.42, None),
    (108.793, 10.03, (1.85478, 24.8)),
    (-32.591, 2.0, (1.89286, 20)),
    (1236.437, 0.19, None),  # 30
    (0.0, 2.2, (1.51633, 64.1)),
    (0.0, 62.03, None),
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
