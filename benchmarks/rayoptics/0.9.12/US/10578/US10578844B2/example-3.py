"""US10578844B2/example-3: zoom lens, 25 elements, 72 to 177 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d15, d45
    1: (72.0, 4.1, 16.9, 1.0, 28.834, 10.397, 37.334233),
    2: (100.0, 4.1, None, 16.852, 21.39, 1.988, 37.333635),
    3: (177.0, 4.1, None, 34.493, 1.0, 4.737, 37.334103),
}


def rows(d5, d12, d15, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.2391, 1.2, (1.80518, 25.45)),  # 1
        (62.0687, 11.453, (1.433848, 95.23)),
        (-651.779, 0.1, None),
        (65.4552, 7.206, (1.433848, 95.23)),
        (253.2044, d5, None),  # 5
        (95.5535, 1.2, (1.883, 40.66)),
        (29.5434, 5.992, None),
        (-86.3695, 1.2, (1.49782, 82.57)),
        (31.7368, 5.301, (1.84666, 23.8)),
        (578.5867, 18.487, None),  # 10
        (-40.7518, 1.2, (1.902, 25.26)),
        (-74.2042, d12, None),
        (102.8697, 1.2, (1.95, 29.37)),
        (43.1725, 4.96, (1.67003, 47.14)),
        (-89.2434, d15, None),  # 15
        (204.9923, 2.866, (1.49782, 82.57)),
        (-121.8504, 0.1, None),
        (0.0, 0.1, None),  # 18: stop
        (68.7782, 2.974, (1.49782, 82.57)),
        (3503.5297, 0.1, None),  # 20
        (39.1139, 3.291, (1.49782, 82.57)),
        (123.1531, 2.595, None),
        (-98.9742, 1.2, (1.6516, 58.57)),
        (16.6522, 3.495, (1.834, 37.18)),
        (24.9923, 16.869, None),  # 25
        (35.1436, 1.2, (1.84666, 23.8)),
        (21.936, 5.242, (1.49782, 82.57)),
        (-240.8524, 0.1, None),
        (33.8985, 3.887, (1.49782, 82.57)),
        (-250.0536, 0.155, None),  # 30
        (48.2044, 3.232, (1.49782, 82.57)),
        (-221.4035, 1.0, None),
        (34.8138, 1.2, (1.883, 40.66)),
        (18.4001, 4.275, None),
        (136.9381, 1.2, (1.883, 40.66)),  # 35
        (19.0438, 2.715, (1.84666, 23.8)),
        (31.9873, 6.398, None),
        (-20.0907, 1.2, (1.83481, 42.73)),
        (-31.8848, 0.1, None),
        (154.9619, 5.445, (1.80518, 25.45)),  # 40
        (-26.2808, 5.267, None),
        (-21.4608, 1.2, (1.883, 40.66)),
        (-85.6881, 0.1, None),
        (41.2616, 4.655, (1.49782, 82.57)),
        (74612.051, d45, None),  # 45
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
