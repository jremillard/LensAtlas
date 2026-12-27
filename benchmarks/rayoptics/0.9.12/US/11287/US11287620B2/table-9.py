"""US11287620B2/table-9: camera lens, 22 elements, 72.08 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 72.08 / 4.6
HALF_FIELD = 16.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (186.417, 4.05, (1.48749, 70.2)),  # 1
    (-1822.306, 0.2, None),
    (95.344, 1.95, (1.738, 32.3)),
    (59.003, 7.42, (1.497, 81.6)),
    (4141.382, 2.95, None),  # 5
    (98.011, 1.34, (1.738, 32.3)),
    (65.395, 4.0, (1.6516, 58.5)),
    (-1355.397, 3.0, None),
    (-209.666, 1.0, (1.6516, 58.5)),
    (23.388, 1.4, None),  # 10
    (23.552, 2.6, (1.80518, 25.4)),
    (37.887, 16.46, None),
    (-149.496, 1.0, (1.95375, 32.3)),
    (108.565, 2.0, None),
    (-90.953, 1.2, (1.804, 46.5)),  # 15
    (40.982, 2.4, (1.8081, 22.8)),
    (853.949, 24.079, None),
    (0.0, 2.0, None),  # 18: stop
    (63.174, 3.93, (1.804, 46.5)),
    (-84.994, 0.2, None),  # 20
    (48.043, 5.26, (1.59522, 67.7)),
    (-43.499, 1.2, (2.00069, 25.5)),
    (-376.671, 4.659, None),
    (-110.331, 1.0, (1.90366, 31.3)),
    (110.962, 1.28, None),  # 25
    (71.711, 3.04, (1.5941, 60.5)),
    (-224.85, 0.2, None),
    (58.111, 3.0, (1.804, 46.5)),
    (-261.671, 2.0, None),
    (-279.636, 1.8, (1.80518, 25.4)),  # 30
    (-50.194, 1.2, None),
    (-46.652, 0.95, (1.7725, 49.6)),
    (45.68, 28.918, None),
    (109.803, 6.56, (1.60342, 38)),
    (-22.102, 1.2, (1.91082, 35.2)),  # 35
    (-56.098, 2.515, None),
    (-27.654, 1.15, (1.83481, 42.7)),
    (-93.015, 0.2, None),
    (5565.113, 3.9, (1.64769, 33.8)),
    (-53.577, 38.256, None),  # 40
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.996558, None),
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
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[39:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
