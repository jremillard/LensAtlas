"""US8867143B2/example-1: zoom lens, 21 elements, 72.11 to 193.4 mm, f/4. RayOptics 0.9.12.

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
    1: (72.11, 4.0, 16.7, 2.37, 28.82, 16.3),
    2: (131.37, 4.0, 9.35, 31.13, 15.21, 1.16),
    3: (193.4, 4.0, 6.38, 42.35, 0.95, 4.19),
}


def rows(d6, d13, d16):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.925, 2.1, (1.69895, 30.1)),  # 1
        (65.156, 0.31, None),
        (66.709, 8.35, (1.43387, 95.1)),
        (1206.703, 0.15, None),
        (71.044, 7.34, (1.497, 81.5)),  # 5
        (1793.281, d6, None),
        (157.425, 1.2, (1.804, 46.6)),
        (31.727, 6.84, None),
        (-134.64, 1.25, (1.497, 81.5)),
        (33.05, 4.77, (1.80518, 25.4)),  # 10
        (493.419, 3.61, None),
        (-47.186, 1.25, (1.801, 35)),
        (-172.301, d13, None),
        (190.401, 4.9, (1.6968, 55.5)),
        (-29.377, 1.4, (1.83481, 42.7)),  # 15
        (-68.103, d16, None),
        (0.0, 1.4, None),  # 17: stop
        (62.76, 3.57, (1.6727, 32.1)),
        (-98.523, 0.2, None),
        (42.855, 3.8, (1.6968, 55.5)),  # 20
        (80.685, 2.44, None),
        (-91.944, 1.6, (1.80518, 25.4)),
        (28.001, 5.04, (1.59282, 68.6)),
        (-77.381, 0.71, None),
        (1629.791, 1.37, (1.84666, 23.9)),  # 25
        (36.519, 3.14, None),
        (-64.404, 2.05, (1.6223, 53.2)),
        (31.211, 4.32, (1.80809, 22.8)),
        (-119.497, 38.39, None),
        (357.537, 5.04, (1.72, 50.2)),  # 30
        (-53.635, 0.5, None),
        (62.636, 7.26, (1.6223, 53.2)),
        (-43.07, 1.5, (1.883, 40.8)),
        (645.292, 2.78, None),
        (-131.214, 1.5, (1.834, 37.2)),  # 35
        (45.5, 3.29, None),
        (43.514, 3.54, (1.883, 40.8)),
        (96.86, 50.12, None),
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
