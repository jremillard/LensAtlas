"""US8339713B2/example-5: zoom lens, 19 elements, 56.5 to 293.99 mm, f/4.5 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d5, d14, d24, d29, d35
    1: (56.5, 4.5, 14.67, 2.97, 43.61, 2.9, 13.6, 42.043596),
    2: (132.0, 5.13, None, 47.15, 31.81, 1.17, 7.0, 62.202832),
    3: (293.99, 5.88, None, 57.61, 1.1, 1.0, 10.12, 90.171598),
}


def rows(d5, d14, d24, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (164.0915, 4.0, (1.58913, 61.13)),  # 1
        (-638.686, 0.2, None),
        (94.8774, 1.6, (1.80518, 25.42)),
        (64.8456, 5.63, (1.49782, 82.56)),
        (516.7029, d5, None),  # 5
        (-330.2957, 1.2, (1.744, 44.79)),
        (29.7015, 2.86, None),
        (31.7988, 2.85, (1.84666, 23.78)),
        (61.3115, 4.64, None),
        (-86.2506, 2.69, (1.9503, 29.37)),  # 10
        (-38.7665, 1.2, (1.62041, 60.32)),
        (-204.569, 1.43, None),
        (-54.3223, 1.2, (1.744, 44.79)),
        (-1429.453, d14, None),
        (91.9069, 2.94, (1.6968, 55.53)),  # 15
        (-192.3532, 0.2, None),
        (64.9048, 2.64, (1.58913, 61.16)),
        (385.2001, 0.2, None),
        (41.6613, 5.4, (1.49782, 82.56)),
        (-54.4396, 1.2, (1.8044, 39.58)),  # 20
        (71.3743, 1.42, None),
        (0.0, 10.44, None),  # 22: stop
        (-167.2881, 1.59, (1.58913, 61.16)),
        (-113.9496, d24, None),
        (-1216.0789, 1.2, (1.744, 44.79)),  # 25
        (31.1523, 5.72, (1.5098, 68.08)),
        (-58.8789, 0.2, None),
        (84.51, 2.98, (1.62041, 60.32)),
        (-131.5135, d29, None),
        (784.2672, 1.2, (1.80217, 43.78)),  # 30
        (34.0761, 1.9, None),
        (33.1208, 4.61, (1.62004, 36.26)),
        (-33.2986, 2.94, None),
        (-28.7135, 1.2, (1.7725, 49.6)),
        (118.6789, d35, None),  # 35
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
