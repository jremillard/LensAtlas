"""US12392991B2/example-2: camera lens, 15 elements, 101.78 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 101.78 / 1.85
HALF_FIELD = 12.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.657, 7.33, (1.84666, 23.8)),  # 1
    (409.336, 0.2, None),
    (40.298, 9.91, (1.497, 81.5)),
    (779.127, 2.2, (1.7552, 27.5)),
    (31.274, 3.03, None),  # 5
    (40.78, 8.97, (1.497, 81.5)),
    (-103.5, 1.6, (1.85478, 24.8)),
    (-806.192, 2.0, None),
    (0.0, 2.0, None),  # 9: stop
    (-591.831, 1.53, (1.60311, 60.6)),  # 10
    (37.539, 13.55, None),
    (69.246, 1.3, (1.84666, 23.9)),
    (30.666, 5.47, (1.804, 46.5)),
    (6151.241, 2.0, None),
    (186.758, 4.22, (1.8081, 22.8)),  # 15
    (-45.46, 1.2, (1.68893, 31.1)),
    (43.17, 2.73, None),
    (-148.577, 1.3, (1.56732, 42.8)),
    (82.711, 2.36, None),
    (35.376, 9.14, (1.60311, 60.6)),  # 20
    (-69.076, 11.6, None),
    (-42.878, 1.55, (1.62004, 36.3)),
    (97.308, 0.2, None),
    (58.76, 6.5, (1.84666, 23.8)),
    (-79.431, 6.16, None),  # 25
    (-27.942, 2.0, (1.66672, 48.3)),
    (-58.434, 12.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.4, None),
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
