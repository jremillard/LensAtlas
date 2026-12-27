"""US11287620B2/table-29: camera lens, 25 elements, 72.08 mm, f/2.9. RayOptics 0.9.12.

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
HALF_FIELD = 16.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (101.46, 2.7, (1.85883, 30)),  # 1
    (66.915, 13.71, (1.5941, 60.5)),
    (-1371.819, 1.2, None),
    (67.496, 4.82, (1.48749, 70.2)),
    (92.998, 0.5, None),  # 5
    (85.477, 2.07, (1.72047, 34.7)),
    (44.079, 1.3, None),
    (47.0, 10.66, (1.5941, 60.5)),
    (30296.049, 2.0, None),
    (-504.435, 1.37, (1.7725, 49.6)),  # 10
    (33.0, 4.3, (1.84666, 23.8)),
    (54.479, 17.0, None),
    (-152.165, 1.33, (1.90043, 37.4)),
    (69.197, 4.5, None),
    (-95.66, 1.43, (1.497, 81.6)),  # 15
    (61.219, 4.56, (2.0509, 26.9)),
    (794.082, 43.514, None),
    (0.0, 2.5, None),  # 18: stop
    (450.007, 5.61, (1.90366, 31.3)),
    (-83.998, 0.2, None),  # 20
    (115.169, 9.32, (1.497, 81.6)),
    (-51.093, 1.63, (2.001, 29.1)),
    (-531.092, 27.812, None),
    (63.003, 5.88, (1.91082, 35.2)),
    (-1550.091, 0.2, None),  # 25
    (-6787.793, 1.22, (1.90366, 31.3)),
    (41.335, 9.69, (1.53775, 74.7)),
    (-109.863, 1.7, None),
    (38.816, 6.5, (1.497, 81.6)),
    (-94.506, 1.26, (1.90366, 31.3)),  # 30
    (41.448, 4.14, None),
    (53.883, 5.77, (1.90366, 31.3)),
    (-111.107, 1.8, None),
    (258.0, 3.6, (1.84666, 23.8)),
    (-65.396, 1.15, (1.6516, 58.5)),  # 35
    (27.068, 7.5, None),
    (-33.923, 1.13, (1.6516, 58.5)),
    (-55.833, 2.6, None),
    (96.283, 4.67, (1.7552, 27.5)),
    (-61.974, 2.0, None),  # 40
    (224.495, 5.46, (1.51633, 64.1)),
    (-30.52, 1.32, (2.001, 29.1)),
    (217.587, 29.767, None),
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 1.002071, None),  # 45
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
# From surface 43, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[42:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
