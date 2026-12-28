"""US10228534B2/example-2: telephoto lens, 17 elements, 780 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 780 / 5.8
HALF_FIELD = 1.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (304.232, 11.77, (1.59551, 39.2)),  # 1
    (-3473.263, 130.0, None),
    (135.555, 14.53, (1.43387, 95.1)),
    (-474.298, 0.42, None),
    (-431.027, 4.0, (1.738, 32.3)),  # 5
    (247.15, 3.0, None),
    (88.485, 12.33, (1.43387, 95.1)),
    (462.085, 1.0, None),
    (73.802, 4.5, (1.65412, 39.7)),
    (57.758, 35.94, None),  # 10
    (249.332, 8.55, (1.80809, 22.8)),
    (-145.324, 2.6, (1.85478, 24.8)),
    (149.847, 54.41, None),
    (0.0, 6.99, None),  # 14: stop
    (236.895, 1.9, (1.83481, 42.7)),  # 15
    (79.511, 5.11, (1.53775, 74.7)),
    (-211.462, 41.94, None),
    (270.103, 2.34, (1.80518, 25.4)),
    (-92.625, 1.62, (1.62299, 58.2)),
    (39.986, 2.11, None),  # 20
    (-65.825, 1.57, (1.7725, 49.6)),
    (149.119, 2.19, None),
    (80.993, 3.17, (1.6398, 34.5)),
    (-114.908, 50.87, None),
    (-494.014, 7.22, (1.6727, 32.1)),  # 25
    (-29.034, 1.8, (1.83481, 42.7)),
    (143.833, 1.45, None),
    (81.978, 9.87, (1.738, 32.3)),
    (-38.887, 1.8, (1.92286, 18.9)),
    (-74.668, 65.0, None),  # 30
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
