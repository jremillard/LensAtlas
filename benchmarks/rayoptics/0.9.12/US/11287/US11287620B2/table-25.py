"""US11287620B2/table-25: camera lens, 25 elements, 72.08 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 72.08 / 2.9
HALF_FIELD = 16.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (218.592, 2.7, (1.85478, 24.8)),  # 1
    (125.729, 10.64, (1.497, 81.6)),
    (-278.494, 0.2, None),
    (88.406, 6.7, (1.53775, 74.7)),
    (254.754, 1.2, None),  # 5
    (89.588, 2.07, (1.738, 32.3)),
    (48.571, 1.3, None),
    (52.655, 8.97, (1.618, 63.4)),
    (-312547.76, 2.0, None),
    (-425.796, 1.37, (1.76385, 48.5)),  # 10
    (33.583, 3.9, (1.84666, 23.8)),
    (56.336, 16.03, None),
    (-118.862, 1.33, (1.741, 52.7)),
    (123.46, 4.5, None),
    (-63.716, 1.43, (1.72916, 54.1)),  # 15
    (79.097, 5.96, (1.85478, 24.8)),
    (-159.183, 38.29, None),
    (0.0, 2.5, None),  # 18: stop
    (-2372.949, 4.41, (1.90043, 37.4)),
    (-83.332, 0.2, None),  # 20
    (91.261, 9.32, (1.497, 81.6)),
    (-47.098, 1.63, (2.001, 29.1)),
    (-258.484, 18.843, None),
    (72.775, 5.38, (1.90043, 37.4)),
    (-1116.604, 0.2, None),  # 25
    (2238.885, 1.22, (1.91082, 35.2)),
    (52.682, 8.59, (1.497, 81.6)),
    (-88.227, 3.003, None),
    (44.376, 7.9, (1.497, 81.6)),
    (-80.836, 1.26, (1.8044, 39.6)),  # 30
    (54.6, 3.546, None),
    (85.944, 4.3, (1.90366, 31.3)),
    (-124.309, 1.8, None),
    (100.024, 4.98, (1.84666, 23.8)),
    (-89.303, 0.543, None),  # 35
    (-76.657, 1.15, (1.72, 50.2)),
    (27.2, 6.5, None),
    (-45.0, 1.13, (1.6516, 58.5)),
    (-88.138, 4.223, None),
    (84.857, 5.07, (1.70154, 41.2)),  # 40
    (-166.669, 2.0, None),
    (-900.972, 8.46, (1.6516, 58.5)),
    (-26.886, 1.32, (2.001, 29.1)),
    (-448.101, 29.621, None),
    (0.0, 1.5, (1.5168, 64.2)),  # 45
    (0.0, 0.999351, None),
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
# From surface 44, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[43:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
