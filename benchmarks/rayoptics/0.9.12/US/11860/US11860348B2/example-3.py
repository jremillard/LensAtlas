"""US11860348B2/example-3: zoom lens, 18 elements, 154.5 to 585 mm, f/5.1 to 6.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d7, d12, d24, d26, d28, d33
    1: (154.5, 5.1, 7.97, 3.19, 8.68, 38.93, 25.3, 18.09, 30.52, 15.0),
    2: (312.26, 5.81, 3.96, 59.57, 2.3, 23.6, 19.17, 11.14, 16.75, 57.16),
    3: (585.0, 6.51, 2.12, 109.32, 2.56, 3.38, 1.46, 18.91, 8.33, 95.75),
}


def rows(d5, d7, d12, d24, d26, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.343, 10.4, (1.497, 81.5)),  # 1
        (-1178.632, 60.88, None),
        (134.515, 8.51, (1.497, 81.5)),
        (-193.641, 2.0, (1.804, 46.5)),
        (211.141, d5, None),  # 5
        (133.079, 2.94, (1.68893, 31.1)),
        (497.101, d7, None),
        (184.983, 1.0, (1.90043, 37.4)),
        (72.74, 2.8, None),
        (-99.328, 1.0, (1.7859, 44.2)),  # 10
        (74.759, 3.23, (1.85478, 24.8)),
        (-703.689, d12, None),
        (886.009, 4.1, (1.51742, 52.4)),
        (-45.297, 0.15, None),
        (112.007, 5.59, (1.48749, 70.2)),  # 15
        (-31.443, 1.6, (1.90043, 37.4)),
        (-166.051, 2.0, None),
        (-41.628, 1.8, (1.90043, 37.4)),
        (-153.362, 2.05, None),
        (0.0, 5.08, None),  # 20: stop
        (-1339.263, 4.46, (1.51742, 52.4)),
        (-38.669, 7.86, None),
        (-617.496, 2.79, (1.51742, 52.4)),
        (-75.09, d24, None),
        (110.379, 1.4, (1.59282, 68.6)),  # 25
        (44.592, d26, None),
        (81.873, 4.83, (1.51742, 52.4)),
        (-93.55, d28, None),
        (179.629, 1.6, (1.497, 81.5)),
        (48.683, 5.64, None),  # 30
        (-49.626, 1.8, (1.497, 81.5)),
        (79.591, 2.79, (1.85478, 24.8)),
        (167.47, d33, None),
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
