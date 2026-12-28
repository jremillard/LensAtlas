"""US8867143B2/example-3: zoom lens, 22 elements, 72.11 to 193.4 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d41
    1: (72.11, 4.0, 16.7, 2.03, 26.8, 18.03, 49.05),
    2: (132.09, 4.0, 9.3, 30.58, 14.1, 1.46, 49.77),
    3: (193.4, 4.0, 6.38, 41.73, 1.28, 2.85, 50.05),
}


def rows(d6, d13, d16, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.942, 2.1, (1.72047, 34.7)),  # 1
        (64.514, 0.46, None),
        (67.415, 8.51, (1.43387, 95.1)),
        (7799.242, 0.15, None),
        (64.986, 8.2, (1.43875, 94.9)),  # 5
        (-4511.65, d6, None),
        (136.575, 1.2, (1.804, 46.6)),
        (32.132, 7.99, None),
        (-67.699, 1.25, (1.497, 81.5)),
        (38.466, 4.77, (1.80518, 25.4)),  # 10
        (-331.876, 2.89, None),
        (-49.886, 1.25, (1.801, 35)),
        (-302.862, d13, None),
        (190.408, 5.9, (1.6968, 55.5)),
        (-28.467, 1.4, (1.8348, 42.7)),  # 15
        (-65.753, d16, None),
        (0.0, 1.4, None),  # 17: stop
        (63.068, 3.57, (1.6727, 32.1)),
        (-101.907, 0.2, None),
        (41.704, 3.8, (1.6968, 55.5)),  # 20
        (85.528, 2.6, None),
        (-100.149, 1.6, (1.80518, 25.4)),
        (26.371, 5.04, (1.59282, 68.6)),
        (-77.054, 0.58, None),
        (-1700.67, 1.37, (1.84666, 23.9)),  # 25
        (36.486, 2.96, None),
        (-67.657, 2.05, (1.6223, 53.2)),
        (30.006, 4.32, (1.80809, 22.8)),
        (-124.655, 18.13, None),
        (0.0, 3.6, None),  # 30
        (-10636.7, 3.0, (1.6223, 53.2)),
        (-355.643, 12.99, None),
        (-232.907, 4.14, (1.72047, 34.7)),
        (-46.764, 0.5, None),
        (54.282, 7.21, (1.59282, 68.6)),  # 35
        (-43.153, 1.5, (1.883, 40.8)),
        (-1721.54, 2.63, None),
        (-110.459, 1.5, (1.834, 37.2)),
        (45.45, 3.29, None),
        (43.514, 3.54, (1.883, 40.8)),  # 40
        (96.86, d41, None),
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
