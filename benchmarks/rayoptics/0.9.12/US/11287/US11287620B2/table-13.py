"""US11287620B2/table-13: camera lens, 19 elements, 72.08 mm, f/4.6. RayOptics 0.9.12.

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
HALF_FIELD = 17.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (95.549, 5.4, (1.48749, 70.2)),  # 1
    (0.0, 0.2, None),
    (93.98, 1.95, (1.834, 37.2)),
    (54.009, 8.1, (1.497, 81.6)),
    (538.374, 2.95, None),  # 5
    (71.512, 5.59, (1.51823, 59)),
    (-98.08, 1.38, (1.95375, 32.3)),
    (-194.492, 2.0, None),
    (-230.444, 1.0, (1.755, 52.3)),
    (27.962, 1.4, None),  # 10
    (26.42, 2.4, (1.84666, 23.8)),
    (41.166, 12.183, None),
    (-67.46, 1.0, (1.788, 47.4)),
    (38.494, 2.9, (1.85478, 24.8)),
    (427.561, 2.0, None),  # 15
    (-83.084, 1.0, (1.83481, 42.7)),
    (873.197, 26.445, None),
    (0.0, 2.0, None),  # 18: stop
    (127.859, 2.93, (1.804, 46.5)),
    (-88.194, 0.2, None),  # 20
    (51.974, 5.17, (1.497, 81.6)),
    (-44.897, 1.2, (1.90366, 31.3)),
    (-162.261, 20.007, None),
    (81.995, 1.2, (2.001, 29.1)),
    (35.316, 5.0, (1.48749, 70.2)),  # 25
    (-133.881, 0.2, None),
    (52.803, 2.0, (1.90043, 37.4)),
    (336.536, 5.0, None),
    (111.476, 1.0, (1.66672, 48.3)),
    (30.261, 27.189, None),  # 30
    (-37.239, 1.2, (1.48749, 70.2)),
    (70.193, 5.55, (1.762, 40.1)),
    (-87.277, 33.975, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.999635, None),  # 35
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
