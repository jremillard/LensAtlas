"""US11372206B2/example-3: camera lens, 14 elements, 96.96 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 96.96 / 2.92
HALF_FIELD = 12.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (181.508, 4.37, (1.755, 52.3)),  # 1
    (-93.628, 0.2, None),
    (46.19, 4.55, (1.618, 63.4)),
    (-3054.076, 1.15, None),
    (-108.797, 2.0, (1.84666, 23.8)),  # 5
    (98.57, 0.19, None),
    (41.581, 3.1, (1.59522, 67.7)),
    (109.862, 1.93, None),
    (181.348, 1.5, (2.001, 29.1)),
    (37.857, 2.58, None),  # 10
    (-389.867, 1.5, (1.8919, 37.1)),
    (27.6, 4.38, (1.95906, 17.5)),
    (159.635, 20.87, None),
    (0.0, 1.07, None),  # 14: stop
    (179.704, 3.78, (1.804, 46.5)),  # 15
    (-57.235, 0.19, None),
    (53.636, 6.32, (1.755, 52.3)),
    (-31.881, 1.5, (1.89286, 20.4)),
    (-120.842, 1.64, None),
    (-97.161, 2.97, (1.92286, 18.9)),  # 20
    (-30.599, 0.99, (1.72047, 34.7)),
    (39.794, 29.87, None),
    (-24.877, 1.99, (1.755, 52.3)),
    (504.684, 0.19, None),
    (73.407, 9.13, (1.48749, 70.2)),  # 25
    (-38.742, 10.61, None),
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
