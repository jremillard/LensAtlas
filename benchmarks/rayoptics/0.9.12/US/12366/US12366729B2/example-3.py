"""US12366729B2/example-3: telephoto lens, 17 elements, 298.395 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 298.395 / 2.9
HALF_FIELD = 4.122

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (444.6622, 5.8, (1.5186, 69.89)),  # 1
    (-1805.3921, 0.3, None),
    (118.6028, 10.8, (1.433852, 95.25)),
    (266.7981, 56.0, None),
    (103.1499, 10.0, (1.433852, 95.25)),  # 5
    (5183.3946, 1.5214, None),
    (106.1505, 6.5, (1.66382, 27.35)),
    (190.2018, 6.5352, None),
    (1830.9853, 2.4, (1.749505, 35.33)),
    (49.1468, 7.2, (1.49782, 82.57)),  # 10
    (102.2136, 26.5599, None),
    (76.9272, 5.7, (1.59349, 66.99)),
    (1556.3561, 3.8258, None),
    (-18858.339, 2.0, (1.48749, 70.31)),
    (108.9124, 4.0, (1.90366, 31.27)),  # 15
    (67.162, 7.078, None),
    (0.0, 2.9427, None),  # 17: stop
    (3164.6712, 4.4048, (1.84666, 23.8)),
    (-80.2517, 1.7, (1.673, 38.15)),
    (80.2854, 4.8902, None),  # 20
    (-82.7984, 1.7, (1.744, 44.81)),
    (-141.1755, 3.0, None),
    (98.5101, 2.4324, (1.66446, 35.87)),
    (182.7877, 42.0611, None),
    (97.7414, 6.5, (1.72916, 54.61)),  # 25
    (-177.4418, 4.7096, None),
    (0.0, 1.5, (1.5168, 64.14)),
    (0.0, 8.9266, None),
    (118.9502, 2.4, (1.72, 43.61)),
    (32.2853, 9.9123, (1.673, 38.15)),  # 30
    (-907.3884, 3.5, None),
    (-99.618, 1.7, (2.001, 29.12)),
    (400.0, 54.5012, None),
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
