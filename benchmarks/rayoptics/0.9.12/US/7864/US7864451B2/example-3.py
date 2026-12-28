"""US7864451B2/example-3: telephoto lens, 15 elements, 103 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 103 / 2.92
HALF_FIELD = 11.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (114.942, 5.89, (1.72916, 54.7)),  # 1
    (-142.878, 0.15, None),
    (46.758, 5.21, (1.72916, 54.7)),
    (230.168, 2.57, None),
    (-148.763, 1.8, (1.801, 35)),  # 5
    (42.577, 0.73, None),
    (39.606, 6.31, (1.497, 81.5)),
    (-104.794, 1.31, None),
    (-2039.621, 1.4, (1.72047, 34.7)),
    (26.382, 4.87, None),  # 10
    (-58.839, 1.3, (1.53172, 48.8)),
    (31.229, 4.4, (1.84666, 23.9)),
    (-1411.125, 20.23, None),
    (-770.878, 2.2, (1.83481, 42.7)),
    (-150.612, 1.5, None),  # 15
    (0.0, 2.14, None),
    (0.0, 22.21, None),  # 17: stop
    (135.63, 4.0, (1.64, 60.1)),
    (-65.904, 0.5, None),
    (64.131, 5.72, (1.72916, 54.7)),  # 20
    (-59.208, 2.0, (1.84666, 23.9)),
    (166.52, 3.0, None),
    (-250.206, 2.9, (1.84666, 23.8)),
    (-71.103, 1.45, (1.71999, 50.2)),
    (39.068, 9.52, None),  # 25
    (-59.01, 2.4, (1.53172, 48.8)),
    (-109.061, 0.15, None),
    (88.965, 4.2, (1.7432, 49.3)),
    (-144.327, 44.41, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
