"""US12422653B2/example-1: zoom lens, 16 elements, 28.8 to 79.99 mm, f/5.6 to 5.59. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (28.8, 5.6, 16.9, 1.0, 19.68),
    2: (41.71, 5.6, 11.85, 19.07, 14.97),
    3: (79.99, 5.59, 6.24, 38.36, 1.0),
}


def rows(d6, d15):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.533, 1.0, (1.85478, 24.8)),  # 1
        (41.3, 0.3, None),
        (43.262, 2.96, (1.6968, 55.5)),
        (91.486, 0.1, None),
        (66.448, 3.23, (1.59522, 67.7)),  # 5
        (-18590.409, d6, None),
        (17.356, 1.0, (1.804, 46.5)),
        (14.61, 2.32, None),
        (708.342, 1.0, (1.804, 46.5)),
        (13.667, 1.96, (1.8081, 22.8)),  # 10
        (33.241, 3.45, None),
        (-20.964, 0.84, (1.883, 40.8)),
        (-32.689, 0.0, None),
        (67.508, 1.13, (1.90525, 35)),
        (108.263, d15, None),  # 15
        (0.0, 1.32, None),  # 16: stop
        (0.0, 10.0, (1.51633, 64.1)),
        (0.0, 10.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
        (0.0, 10.0, (1.51633, 64.1)),  # 20
        (0.0, 10.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
        (32.482, 2.44, (1.53775, 74.7)),
        (-33.96, 0.1, None),
        (16.125, 3.15, (1.43875, 94.9)),  # 25
        (-40.802, 1.03, (1.85478, 24.8)),
        (97.774, 5.37, None),
        (26.279, 2.95, (1.72047, 34.7)),
        (-14.43, 0.82, (1.6968, 55.5)),
        (11.44, 2.59, None),  # 30
        (-14.957, 0.78, (1.883, 40.8)),
        (-19.637, 1.4, None),
        (53.143, 0.78, (1.9165, 31.6)),
        (17.979, 2.05, (1.68893, 31.1)),
        (-79.431, 33.27, None),  # 35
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
