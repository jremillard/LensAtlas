"""US8665531B2/example-4: zoom lens, 17 elements, 104.16 to 269.58 mm, f/4.6 to 5.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d9, d14, d21, d29, d34
    1: (104.16, 4.6, 11.73, 6.38, 34.87, 18.39, 33.9, 58.3),
    2: (166.66, 5.2, 7.4, 32.99, 37.94, 0.35, 22.55, 84.63),
    3: (391.0, 5.8, 3.17, 66.68, 4.91, 31.1, 3.47, 106.0),
    4: (124.36, 5.2, 9.87, 16.04, 37.79, 8.2, 28.8, 70.68),
    5: (269.58, 5.8, 4.59, 55.58, 29.45, 1.53, 12.45, 102.05),
}


def rows(d9, d14, d21, d29, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (81.794, 7.1, (1.51823, 59)),
        (286.309, 0.15, None),
        (91.0, 3.5, (1.94595, 18)),
        (50.074, 0.0, None),  # 5
        (50.074, 4.45, (1.65696, 19.7)),
        (77.991, 0.0, None),
        (77.991, 8.7, (1.51742, 52.4)),
        (1000.0, d9, None),
        (-109.636, 1.4, (1.72916, 54.7)),  # 10
        (61.974, 3.3, None),
        (-69.352, 1.4, (1.6228, 57.1)),
        (104.877, 2.7, (1.84666, 23.8)),
        (-162.959, d14, None),
        (3474.692, 4.8, (1.43875, 95)),  # 15
        (-82.584, 1.2, None),
        (-46.083, 2.0, (1.6968, 55.5)),
        (-64.021, 0.2, None),
        (85.455, 3.0, (1.62299, 58.1)),
        (254.995, 2.5, None),  # 20
        (0.0, d21, None),  # 21: stop
        (959.956, 3.3, (1.48749, 70.2)),
        (-76.555, 0.15, None),
        (309.901, 1.5, (1.80518, 25.4)),
        (46.588, 1.3, None),  # 25
        (66.262, 3.3, (1.48749, 70.2)),
        (-390.093, 0.15, None),
        (52.049, 4.0, (1.66672, 48.3)),
        (-413.594, d29, None),
        (476.334, 1.45, (1.8061, 41)),  # 30
        (33.145, 0.33, None),
        (32.955, 4.3, (1.72825, 28.5)),
        (-183.753, 1.45, (1.7725, 49.6)),
        (50.021, d34, None),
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
