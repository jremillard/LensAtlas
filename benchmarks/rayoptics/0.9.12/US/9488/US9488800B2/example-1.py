"""US9488800B2/example-1: wide-angle lens, 14 elements, 24.26 mm, f/4.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 24.26 / 4.95
HALF_FIELD = 52.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.008, 5.75, (1.7725, 49.6)),  # 1
    (87.2, 0.16, None),
    (29.865, 1.68, (1.95906, 17.5)),
    (15.831, 6.55, None),
    (38.477, 1.3, (1.883, 40.8)),  # 5
    (16.232, 3.88, None),
    (53.808, 1.21, (1.883, 40.8)),
    (27.161, 1.94, None),
    (133.93, 19.98, (1.51742, 52.4)),
    (-25.333, 0.16, None),  # 10
    (-55.977, 4.59, (1.6516, 58.5)),
    (19.958, 0.17, None),
    (22.48, 6.07, (1.84666, 23.9)),
    (-11.127, 1.01, (1.8081, 22.8)),
    (-84.935, 2.71, None),  # 15
    (0.0, 11.86, None),  # 16: stop
    (-314.75, 1.0, (1.804, 46.6)),
    (75.464, 0.16, None),
    (26.324, 5.98, (1.54814, 45.8)),
    (-49.905, 0.2, None),  # 20
    (114.38, 1.13, (2.00069, 25.5)),
    (18.06, 12.65, (1.497, 81.6)),
    (-15.408, 1.25, (1.883, 40.8)),
    (-34.861, 0.18, None),
    (-71.558, 5.16, (1.618, 63.4)),  # 25
    (-25.648, 57.0, None),
    (0.0, 1.74, (1.5168, 64.2)),
    (0.0, 2.837361, None),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
