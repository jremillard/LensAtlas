"""US9151935B2/example-4: zoom lens, 22 elements, 205 to 389.98 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d8, d11, d18, d23
    1: (205.0, 4.12, 6.02, 48.26, 3.97, 27.12, 42.45),
    2: (300.75, 4.12, 4.11, 70.15, 8.56, 15.66, 27.42),
    3: (389.98, 4.12, 3.18, 80.31, 10.87, 5.25, 25.37),
}


def rows(d8, d11, d18, d23):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (306.91, 7.87, (1.48749, 70.2)),  # 1
        (-1194.116, 0.3, None),
        (238.395, 3.55, (1.8061, 33.3)),
        (112.398, 0.75, None),
        (119.342, 11.19, (1.43387, 95.1)),  # 5
        (656.834, 0.6, None),
        (113.538, 12.03, (1.497, 81.5)),
        (1176.463, d8, None),
        (328.086, 5.48, (1.90366, 31.3)),
        (-94.381, 2.3, (1.6968, 55.5)),  # 10
        (60.347, d11, None),
        (72.82, 2.1, (1.6968, 55.5)),
        (36.44, 6.51, (1.90366, 31.3)),
        (111.939, 2.01, None),
        (5564.884, 2.0, (1.83481, 42.7)),  # 15
        (84.009, 5.67, None),
        (-67.335, 1.95, (1.83481, 42.7)),
        (301.24, d18, None),
        (1269.777, 4.63, (1.497, 81.5)),
        (-92.392, 0.15, None),  # 20
        (84.456, 2.2, (1.90366, 31.3)),
        (54.991, 7.74, (1.497, 81.5)),
        (-300.79, d23, None),
        (-56.172, 2.0, (1.76182, 26.5)),
        (-80.018, 0.2, None),  # 25
        (73.308, 8.99, (1.59282, 68.6)),
        (-148.746, 11.02, None),
        (0.0, 19.88, None),  # 28: stop
        (162.007, 2.86, (1.8061, 33.3)),
        (-162.007, 1.55, (1.51633, 64.1)),  # 30
        (58.638, 3.21, None),
        (-136.518, 1.5, (1.6516, 58.5)),
        (74.304, 4.93, None),
        (101.244, 5.71, (1.62299, 58.2)),
        (-50.783, 0.92, None),  # 35
        (-39.765, 1.6, (1.8061, 33.3)),
        (-86.503, 44.11, None),
        (66.406, 8.17, (1.57501, 41.5)),
        (-85.296, 2.0, (1.883, 40.8)),
        (901.007, 71.26, None),  # 40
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
