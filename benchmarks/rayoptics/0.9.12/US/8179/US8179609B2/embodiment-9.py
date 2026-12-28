"""US8179609B2/embodiment-9: zoom lens, 22 elements, 7.8 to 169.34 mm, f/1.8 to 2.41. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d25, d42
    1: (7.8, 1.8, 35.19, 0.47, 59.96, 7.45, 12.04, 7.008044),
    2: (16.41, 1.79, 18.53, 21.39, 24.28, 14.28, 19.98, 7.01892),
    3: (169.34, 2.41, 1.86, 53.06, 12.05, 1.44, 13.36, 7.042088),
}


def rows(d11, d18, d21, d25, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-264.864, 2.3, (1.72047, 34.7)),  # 1
        (154.672, 4.15, None),
        (376.534, 2.2, (1.84666, 23.8)),
        (198.226, 9.93, (1.43875, 94.9)),
        (-191.683, 0.4, None),  # 5
        (175.631, 8.85, (1.43387, 95.1)),
        (-274.451, 0.48, None),
        (118.633, 10.4, (1.5924, 68.3)),
        (-358.134, 0.15, None),
        (60.146, 7.15, (1.72916, 54.7)),  # 10
        (115.839, d11, None),
        (66.475, 1.0, (1.883, 40.8)),
        (14.865, 7.25, None),
        (-52.846, 7.26, (1.80809, 22.8)),
        (-13.333, 0.75, (1.883, 40.8)),  # 15
        (88.035, 0.18, None),
        (29.18, 2.35, (1.6668, 33)),
        (61.23, d18, None),
        (-38.685, 0.75, (1.757, 47.8)),
        (78.41, 2.05, (1.84649, 23.9)),  # 20
        (-963.952, d21, None),
        (-145.703, 3.0, (1.64, 60.1)),
        (-43.281, 0.15, None),
        (99.795, 3.46, (1.51633, 64.1)),
        (-99.576, d25, None),  # 25
        (0.0, 2.0, None),  # 26: stop
        (65.397, 5.5, (1.51742, 52.4)),
        (-39.725, 1.0, (1.834, 37.2)),
        (-235.59, 36.0, None),
        (-39.576, 2.38, (1.51633, 64.1)),  # 30
        (-34.024, 0.81, None),
        (295.462, 0.8, (1.801, 35)),
        (33.171, 5.33, (1.50127, 56.5)),
        (-92.205, 0.15, None),
        (79.874, 4.91, (1.48749, 70.2)),  # 35
        (-41.371, 0.85, (1.883, 40.8)),
        (-116.183, 0.29, None),
        (60.283, 3.66, (1.51633, 64.1)),
        (-86.753, 4.5, None),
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
