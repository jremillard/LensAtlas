"""US11467385B2/example-2: telephoto lens, 20 elements, 111.55 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 111.55 / 2.92
HALF_FIELD = 10.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (85.29, 5.22, (1.9165, 31.6)),  # 1
    (-257.004, 2.93, (1.57135, 53)),
    (38.839, 1.99, None),
    (57.219, 6.93, (1.43875, 94.9)),
    (-99.117, 0.1, None),  # 5
    (90.064, 6.53, (1.53775, 74.7)),
    (-49.382, 0.97, (2.001, 29.1)),
    (-279.109, 0.1, None),
    (36.255, 6.06, (1.43875, 94.9)),
    (-103.644, 0.1, None),  # 10
    (-201.431, 0.95, (1.816, 46.6)),
    (30.483, 4.64, None),
    (-93.27, 0.97, (1.59282, 68.6)),
    (32.887, 4.07, (1.78472, 25.7)),
    (227.24, 18.64, None),  # 15
    (0.0, 0.47, None),
    (0.0, 10.24, None),  # 17: stop
    (686.622, 4.34, (1.53775, 74.7)),
    (-53.732, 17.27, None),
    (62.211, 4.29, (1.43875, 94.9)),  # 20
    (-76.198, 0.07, None),
    (93.757, 4.03, (1.53775, 74.7)),
    (-45.927, 1.82, (1.7552, 27.5)),
    (-153.709, 1.12, None),
    (311.541, 4.4, (1.8061, 33.3)),  # 25
    (32.686, 1.36, None),
    (35.676, 2.98, (1.64, 60.1)),
    (43.556, 5.0, (1.95906, 17.5)),
    (50.034, 4.71, None),
    (-1008.598, 5.03, (1.64769, 33.8)),  # 30
    (-22.613, 2.0, (1.51633, 64.1)),
    (57.92, 9.8, None),
    (-20.232, 1.68, (1.53775, 74.7)),
    (-105.272, 0.2, None),
    (68.348, 5.72, (1.755, 52.3)),  # 35
    (-260.009, 22.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.36, None),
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
# From surface 36, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[35:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
