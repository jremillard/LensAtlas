"""US8867143B2/example-2: zoom lens, 22 elements, 72.14 to 193.38 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16
    1: (72.14, 4.0, 16.69, 3.97, 28.89, 15.74),
    2: (130.58, 4.0, 9.41, 32.75, 15.38, 0.48),
    3: (193.38, 4.0, 6.38, 43.98, 1.07, 3.56),
}


def rows(d6, d13, d16):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (142.116, 2.1, (1.72047, 34.7)),  # 1
        (75.448, 0.5, None),
        (75.024, 10.0, (1.43387, 95.1)),
        (-258.928, 0.15, None),
        (59.745, 7.3, (1.43387, 95.1)),  # 5
        (350.491, d6, None),
        (494.288, 1.2, (1.804, 46.6)),
        (32.35, 4.0, None),
        (1145.599, 1.25, (1.497, 81.5)),
        (28.377, 4.77, (1.80518, 25.4)),  # 10
        (222.399, 2.5, None),
        (-49.976, 1.25, (1.801, 35)),
        (-366.162, d13, None),
        (155.236, 4.9, (1.6968, 55.5)),
        (-28.249, 1.4, (1.83481, 42.7)),  # 15
        (-65.951, d16, None),
        (0.0, 1.4, None),  # 17: stop
        (127.375, 3.57, (1.6727, 32.1)),
        (-76.515, 0.2, None),
        (31.655, 3.8, (1.6968, 55.5)),  # 20
        (85.018, 2.24, None),
        (-111.684, 1.6, (1.80518, 25.4)),
        (26.296, 5.04, (1.59282, 68.6)),
        (-75.11, 0.81, None),
        (467.939, 1.37, (1.84666, 23.9)),  # 25
        (29.607, 2.86, None),
        (-61.646, 1.08, (1.6223, 53.2)),
        (24.917, 4.32, (1.80809, 22.8)),
        (-100.428, 16.61, None),
        (160.401, 2.5, (1.76182, 26.5)),  # 30
        (106.675, 15.28, None),
        (-142.61, 3.08, (1.80518, 25.4)),
        (-42.788, 0.5, None),
        (59.299, 6.42, (1.51742, 52.4)),
        (-37.718, 1.5, (2.00069, 25.5)),  # 35
        (-114.687, 1.44, None),
        (-83.271, 1.5, (1.834, 37.2)),
        (56.799, 3.29, None),
        (43.514, 3.54, (1.883, 40.8)),
        (96.86, 39.96, None),  # 40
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
