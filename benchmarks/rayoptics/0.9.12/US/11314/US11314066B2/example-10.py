"""US11314066B2/example-10: camera lens, 16 elements, 72.1 mm, f/4.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 72.1 / 4.68
HALF_FIELD = 16.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (339.1302, 3.342, (1.48749, 70.32)),  # 1
    (-1748.8042, 0.2, None),
    (113.334, 1.7, (1.62004, 36.4)),
    (62.3111, 8.286, (1.497, 81.73)),
    (-790.8224, 2.0, None),  # 5
    (452.0591, 1.3, (1.804, 46.6)),
    (41.1492, 4.042, None),
    (41.3304, 3.091, (1.68893, 31.16)),
    (98.8092, 4.158, None),
    (-68.4923, 1.0, (1.7, 48.1)),  # 10
    (36.0772, 3.318, (1.80518, 25.45)),
    (117.8747, 45.791, None),
    (180.8711, 3.54, (1.804, 46.6)),
    (-64.2101, 0.2, None),
    (40.7438, 5.229, (1.497, 81.73)),  # 15
    (-52.5435, 1.2, (1.85026, 32.35)),
    (200.0407, 1.376, None),
    (0.0, 29.471, None),  # 18: stop
    (68.3281, 1.2, (1.71736, 29.57)),
    (20.1023, 6.0, (1.56732, 42.58)),  # 20
    (-61.5874, 2.0, None),
    (188.7697, 2.905, (1.72825, 28.38)),
    (-56.4394, 0.719, None),
    (-72.6983, 1.0, (1.804, 46.6)),
    (30.93, 16.057, None),  # 25
    (-22.2025, 1.3, (1.6968, 55.52)),
    (-38.2594, 0.2, None),
    (95.0769, 3.373, (1.8061, 40.97)),
    (-205.8129, 38.319131, None),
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
