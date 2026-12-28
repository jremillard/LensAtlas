"""US8736969B2/embodiment-4: zoom lens, 23 elements, 10 to 400.02 mm, f/2.2 to 3.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d28
    1: (10.0, 2.2, 28.81, 0.66, 87.71, 31.45, 1.48),
    2: (400.02, 3.8, 0.79, 91.91, 19.19, 1.89, 8.32),
}


def rows(d10, d18, d21, d28):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1225.539, 3.0, (1.83481, 42.7)),  # 1
        (165.517, 1.1, None),
        (173.193, 15.09, (1.43387, 95.1)),
        (-299.252, 6.88, None),
        (162.204, 15.24, (1.43387, 95.1)),  # 5
        (-441.043, 0.2, None),
        (127.481, 12.29, (1.43387, 95.1)),
        (976.944, 0.2, None),
        (91.332, 10.09, (1.43387, 95.1)),
        (191.653, d10, None),  # 10
        (166.661, 1.0, (1.883, 40.8)),
        (27.236, 6.81, None),
        (-48.075, 0.9, (1.816, 46.6)),
        (52.686, 1.59, None),
        (77.83, 5.71, (1.80809, 22.8)),  # 15
        (-48.026, 0.35, None),
        (-66.391, 1.1, (1.816, 46.6)),
        (-572.2, d18, None),
        (-50.175, 1.3, (1.717, 47.9)),
        (45.885, 2.74, (1.84649, 23.9)),  # 20
        (235.814, d21, None),
        (181.801, 5.05, (1.62041, 60.3)),
        (-59.656, 0.1, None),
        (115.764, 4.73, (1.51633, 64.1)),
        (-87.373, 0.12, None),  # 25
        (76.706, 3.2, (1.48749, 70.2)),
        (306.193, 1.3, (1.6398, 34.5)),
        (237.299, d28, None),
        (0.0, 0.1, None),  # 29: stop
        (38.068, 8.99, (1.48749, 70.2)),  # 30
        (-43.209, 1.5, (1.883, 40.8)),
        (31.781, 50.0, None),
        (-110.294, 3.58, (1.48749, 70.2)),
        (-33.72, 2.0, None),
        (85.972, 1.2, (1.7859, 44.2)),  # 35
        (28.212, 5.97, (1.51742, 52.4)),
        (-74.786, 2.0, None),
        (55.429, 4.61, (1.51742, 52.4)),
        (-52.088, 1.2, (1.83481, 42.7)),
        (55.85, 1.58, None),  # 40
        (74.974, 3.71, (1.48749, 70.2)),
        (-61.862, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 6.8, None),  # 45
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
