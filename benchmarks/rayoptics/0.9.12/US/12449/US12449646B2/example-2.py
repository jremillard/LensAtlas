"""US12449646B2/example-2: telephoto lens, 17 elements, 130.88 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 130.88 / 1.85
HALF_FIELD = 9.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.578, 7.36, (1.84666, 23.8)),  # 1
    (220.228, 0.18, None),
    (68.777, 7.87, (1.497, 81.5)),
    (233.411, 0.2, None),
    (43.359, 11.52, (1.497, 81.5)),  # 5
    (234.472, 1.97, (1.77047, 29.7)),
    (32.656, 3.99, None),
    (52.867, 9.51, (1.497, 81.5)),
    (-92.081, 1.55, (1.77047, 29.7)),
    (14913.98, 2.35, None),  # 10
    (0.0, 2.33, None),  # 11: stop
    (-6588.904, 1.31, (1.618, 63.4)),
    (37.972, 21.92, None),
    (116.582, 1.04, (1.92286, 20.9)),
    (37.606, 5.88, (1.804, 46.5)),  # 15
    (-89.69, 1.73, None),
    (-134.294, 1.68, (1.92286, 20.9)),
    (-69.108, 0.27, None),
    (-96.497, 0.93, (1.91082, 35.3)),
    (46.234, 1.91, None),  # 20
    (40.954, 7.17, (1.62299, 58.2)),
    (-28.195, 1.1, (1.85025, 30.1)),
    (-288.205, 8.98, None),
    (194.608, 5.2, (2.00069, 25.5)),
    (-48.82, 0.29, None),  # 25
    (-92.179, 1.33, (1.6968, 55.5)),
    (27.408, 6.89, (1.7847, 26.3)),
    (139.643, 8.44, None),
    (-28.96, 1.35, (1.497, 81.5)),
    (-84.097, 15.68, None),  # 30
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
