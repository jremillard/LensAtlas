"""US12449646B2/example-4: telephoto lens, 17 elements, 130.95 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 130.95 / 1.86
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.715, 6.98, (1.84666, 23.8)),  # 1
    (245.193, 0.35, None),
    (62.217, 9.16, (1.497, 81.5)),
    (223.597, 0.55, None),
    (56.551, 10.42, (1.497, 81.5)),  # 5
    (799.841, 3.59, (1.77047, 29.7)),
    (33.661, 1.89, None),
    (40.413, 10.28, (1.497, 81.5)),
    (-185.049, 1.9, (1.77047, 29.7)),
    (798.092, 3.38, None),  # 10
    (0.0, 2.45, None),  # 11: stop
    (0.0, 1.35, (1.618, 63.4)),
    (38.615, 24.03, None),
    (157.599, 1.25, (1.92286, 20.9)),
    (47.803, 4.6, (1.804, 46.5)),  # 15
    (-142.411, 1.8, None),
    (-295.214, 2.08, (1.92286, 20.9)),
    (-73.431, 0.97, None),
    (-88.195, 1.0, (1.91082, 35.3)),
    (54.928, 3.89, None),  # 20
    (40.006, 9.01, (1.60311, 60.6)),
    (-50.592, 1.5, (1.84666, 23.8)),
    (797.299, 4.02, None),
    (197.831, 6.5, (2.00069, 25.5)),
    (-52.908, 1.5, None),  # 25
    (-59.824, 1.6, (1.65844, 50.9)),
    (31.679, 7.95, (1.80518, 25.5)),
    (207.181, 8.55, None),
    (-28.564, 1.6, (1.58913, 61.1)),
    (-50.386, 12.63, None),  # 30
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
