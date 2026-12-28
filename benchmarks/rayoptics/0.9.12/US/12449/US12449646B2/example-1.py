"""US12449646B2/example-1: telephoto lens, 17 elements, 130.98 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 130.98 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.412, 7.34, (1.84666, 23.8)),  # 1
    (213.413, 0.18, None),
    (66.92, 8.15, (1.497, 81.5)),
    (229.514, 0.51, None),
    (44.701, 11.3, (1.497, 81.5)),  # 5
    (281.899, 1.98, (1.77047, 29.7)),
    (33.027, 4.18, None),
    (55.707, 9.03, (1.497, 81.5)),
    (-100.128, 1.58, (1.77047, 29.7)),
    (4662.497, 2.47, None),  # 10
    (0.0, 2.47, None),  # 11: stop
    (1897.391, 1.36, (1.618, 63.4)),
    (40.127, 24.4, None),
    (163.663, 1.09, (1.92286, 20.9)),
    (35.445, 5.47, (1.804, 46.5)),  # 15
    (-151.559, 1.79, None),
    (-456.177, 1.66, (1.92286, 20.9)),
    (-112.728, 0.49, None),
    (-181.567, 1.0, (1.90043, 37.4)),
    (60.351, 1.95, None),  # 20
    (46.245, 6.03, (1.60311, 60.6)),
    (-57.425, 1.12, (1.85025, 30.1)),
    (795.125, 8.37, None),
    (200.726, 6.27, (2.00069, 25.5)),
    (-51.399, 0.24, None),  # 25
    (-67.989, 1.34, (1.70154, 41.2)),
    (26.381, 8.87, (1.7847, 26.3)),
    (618.647, 8.59, None),
    (-34.376, 1.35, (1.497, 81.5)),
    (-143.287, 15.66, None),  # 30
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.8, None),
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
