"""US8179609B2/embodiment-10: zoom lens, 22 elements, 7.8 to 170.58 mm, f/1.8 to 2.61. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d28, d42
    1: (7.8, 1.8, 35.19, 0.61, 53.24, 6.32, 7.3, 8.024467),
    2: (11.26, 1.8, 26.03, 9.17, 33.06, 9.16, 16.09, 8.024769),
    3: (170.58, 2.61, 1.85, 48.8, 5.85, 1.44, 11.4, 8.015831),
}


def rows(d11, d18, d21, d28, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-680.431, 2.0, (1.72047, 34.7)),  # 1
        (129.165, 2.73, None),
        (181.676, 2.0, (1.7552, 27.5)),
        (100.762, 11.09, (1.43875, 94.9)),
        (-281.572, 0.4, None),  # 5
        (155.99, 5.67, (1.43387, 95.1)),
        (-5232.758, 0.53, None),
        (106.9, 9.86, (1.5924, 68.3)),
        (-277.87, 0.15, None),
        (56.125, 6.34, (1.755, 52.3)),  # 10
        (107.372, d11, None),
        (72.356, 1.0, (1.883, 40.8)),
        (14.917, 8.29, None),
        (-43.73, 6.76, (1.80809, 22.8)),
        (-12.427, 0.75, (1.883, 40.8)),  # 15
        (98.78, 0.18, None),
        (30.907, 2.17, (1.6668, 33)),
        (72.268, d18, None),
        (-28.934, 0.75, (1.7432, 49.3)),
        (49.837, 2.49, (1.84649, 23.9)),  # 20
        (-2461.973, d21, None),
        (-343.561, 3.41, (1.65844, 50.9)),
        (-41.308, 0.15, None),
        (-141.322, 2.03, (1.53172, 48.8)),
        (-78.049, 0.15, None),  # 25
        (77.33, 6.02, (1.48749, 70.2)),
        (-31.695, 1.0, (1.883, 40.8)),
        (-58.222, d28, None),
        (0.0, 36.0, None),  # 29: stop
        (44.519, 5.42, (1.48749, 70.2)),  # 30
        (-74.737, 1.31, None),
        (-162.457, 1.0, (1.883, 40.8)),
        (25.04, 8.65, (1.48749, 70.2)),
        (-76.098, 0.15, None),
        (74.84, 6.72, (1.48749, 70.2)),  # 35
        (-27.347, 1.0, (1.883, 40.8)),
        (-195.243, 0.29, None),
        (66.614, 5.87, (1.56732, 42.8)),
        (-40.862, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 40
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, d42, None),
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
