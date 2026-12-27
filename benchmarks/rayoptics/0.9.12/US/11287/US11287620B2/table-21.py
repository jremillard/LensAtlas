"""US11287620B2/table-21: camera lens, 25 elements, 72.08 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 72.08 / 2.9
HALF_FIELD = 16.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (211.989, 2.71, (1.85478, 24.8)),  # 1
    (99.937, 0.98, None),
    (119.824, 7.8, (1.497, 81.6)),
    (-1695.428, 0.2, None),
    (87.128, 8.6, (1.72916, 54.1)),  # 5
    (1485.614, 1.2, None),
    (74.974, 2.07, (1.738, 32.3)),
    (47.595, 2.41, None),
    (64.981, 8.7, (1.61997, 63.9)),
    (595.83, 2.0, None),  # 10
    (-839.107, 1.5, (1.788, 47.4)),
    (34.909, 2.0, None),
    (35.588, 3.5, (1.8081, 22.8)),
    (63.361, 16.7, None),
    (-95.248, 1.32, (1.804, 46.6)),  # 15
    (111.987, 4.5, None),
    (-64.408, 1.37, (1.618, 63.4)),
    (149.839, 4.6, (2.0509, 26.9)),
    (-157.19, 40.743, None),
    (301.713, 3.08, (1.90043, 37.4)),  # 20
    (-250.285, 0.2, None),
    (-565.98, 7.16, (1.497, 81.6)),
    (-46.079, 1.53, (2.001, 29.1)),
    (-75.606, 9.075, None),
    (0.0, 2.4, None),  # 25: stop
    (81.83, 1.51, (1.90366, 31.3)),
    (40.84, 7.5, (1.497, 81.6)),
    (-459.366, 0.5, None),
    (43.465, 4.6, (1.85025, 30)),
    (81.416, 3.62, None),  # 30
    (76.442, 5.8, (1.5941, 60.5)),
    (173.707, 1.39, (1.90366, 31.3)),
    (53.463, 5.99, None),
    (73.105, 5.24, (1.755, 52.3)),
    (-158.062, 1.8, None),  # 35
    (258.881, 4.0, (1.84666, 23.8)),
    (-114.093, 1.23, (1.61405, 55)),
    (31.643, 6.5, None),
    (-59.612, 1.14, (1.50137, 56.4)),
    (-1064.653, 3.6, None),  # 40
    (91.538, 4.96, (1.67003, 47.3)),
    (-118.728, 1.58, None),
    (-311.03, 6.88, (1.6485, 53)),
    (-26.359, 1.24, (2.001, 29.1)),
    (-91.199, 50.757, None),  # 45
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 0.998234, None),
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
# From surface 45, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[44:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
