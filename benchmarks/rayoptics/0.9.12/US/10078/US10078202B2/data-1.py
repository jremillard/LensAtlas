"""US10078202B2/data-1: zoom lens, 19 elements, 72.1 to 193.99 mm, f/4.49 to 5.86. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d2, d5, d10, d16, d19, d26, d34
    1: (72.1, 4.49, 16.7, 6.15, 2.0, 26.24, 2.35, 14.47, 6.72, 42.04),
    2: (129.82, 5.4, 9.46, 15.06, 12.45, 10.9, 6.33, 10.61, 4.3, 59.68),
    3: (193.99, 5.86, 6.36, 18.07, 21.35, 1.2, 8.63, 7.62, 1.17, 73.2),
}


def rows(d2, d5, d10, d16, d19, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.007, 3.4, (1.48749, 70.2)),  # 1
        (877.317, d2, None),
        (59.251, 1.25, (1.8, 29.8)),
        (36.447, 5.76, (1.59522, 67.7)),
        (2051.413, d5, None),  # 5
        (176.601, 1.05, (1.7725, 49.6)),
        (30.683, 3.76, None),
        (-70.236, 1.05, (1.58913, 61.1)),
        (34.299, 2.95, (1.80518, 25.4)),
        (223.604, d10, None),  # 10
        (44.779, 3.36, (1.60311, 60.6)),
        (-580.358, 0.15, None),
        (47.706, 4.58, (1.48749, 70.2)),
        (-43.682, 1.05, (1.90366, 31.3)),
        (-249.132, 0.76, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-49.86, 0.9, (1.66998, 39.3)),
        (19.067, 4.5, (1.8, 29.8)),
        (129.584, d19, None),
        (-191.995, 2.74, (1.804, 46.6)),  # 20
        (-37.633, 0.15, None),
        (76.913, 4.84, (1.60311, 60.6)),
        (-22.273, 0.95, (1.90366, 31.3)),
        (-153.966, 0.15, None),
        (40.977, 2.23, (1.7725, 49.6)),  # 25
        (99.139, d26, None),
        (95.597, 0.95, (1.883, 40.8)),
        (29.454, 2.92, None),
        (-51.644, 2.16, (1.84666, 23.8)),
        (-31.31, 8.97, None),  # 30
        (-27.304, 1.05, (1.70154, 41.2)),
        (289.514, 0.28, None),
        (57.032, 2.86, (1.84666, 23.8)),
        (791.169, d34, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
