"""US10746974B2/embodiment-4: telephoto lens, 16 elements, 490 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 490 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (201.829, 12.65, (1.43875, 94.66)),  # 1
    (-2584.782, 145.6, None),
    (99.23, 10.81, (1.43875, 94.66)),
    (-674.848, 0.62, None),
    (-421.257, 1.85, (1.83481, 42.73)),  # 5
    (153.735, 0.11, None),
    (80.555, 8.63, (1.43875, 94.66)),
    (368.255, 28.36, None),
    (74.699, 2.9, (2.00272, 19.32)),
    (98.791, 0.15, None),  # 10
    (78.098, 2.1, (1.83481, 42.74)),
    (38.833, 8.54, (1.437, 95.1)),
    (135.622, 12.05, None),
    (0.0, 3.76, None),  # 14: stop
    (750.127, 1.6, (1.59522, 67.74)),  # 15
    (70.99, 30.8, None),
    (293.983, 1.3, (1.89286, 20.36)),
    (47.43, 4.93, (1.8061, 33.27)),
    (-203.081, 13.38, None),
    (96.113, 4.04, (1.6668, 33.05)),  # 20
    (-51.209, 1.3, (1.59522, 67.74)),
    (50.541, 2.76, None),
    (-130.758, 1.1, (1.7725, 49.6)),
    (65.161, 4.17, None),
    (75.415, 2.87, (1.76182, 26.52)),  # 25
    (-562.596, 32.03, None),
    (67.718, 4.61, (1.66565, 35.64)),
    (-1350.843, 1.5, (1.92286, 20.88)),
    (142.992, 5.0, None),
    (0.0, 2.2, (1.51633, 64.14)),  # 30
    (0.0, 59.42, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
