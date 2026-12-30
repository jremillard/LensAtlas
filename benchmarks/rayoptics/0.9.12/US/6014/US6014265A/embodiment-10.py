"""Zoom lens, 7 elements, 25.8 to 97 mm, f/4.6 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d4, d7, d13, d15
    1: (5.6087, 0.50481, 1.47742, 9.6682, 5.24358),
    2: (7.57576, 6.54922, 6.36732, 4.70712, 20.03919),
    3: (10.2105, 13.59051, 10.52597, 1.41972, 46.3799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.1264, 0.0001393, 8.821e-08, 4.3852e-09, 2.0624e-10),
    14: (-1.2746, 3.1937e-05, 3.9147e-07, -1.7833e-08, 6.3622e-11),
}  # fmt: skip


def rows(d4, d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-26.9886, 1.5, 1.84666),  # 1
        (-79.3757, 0.2764, None),
        (95.4591, 2.506, 1.48749),
        (-33.7409, d4, None),
        (13.1491, 1.992, 1.71736),  # 5
        (20.7672, 4.807, None),
        (0.0, d7, None),
        (-10.6979, 1.2731, 1.80518),
        (-17.4594, 0.3457, None),
        (32.4289, 1.9994, 1.53172),  # 10
        (-59.7777, 0.7706, None),
        (121.1517, 3.0524, 1.51633),
        (-13.2184, d13, None),
        (-9.7829, 1.5, 1.6968),
        (282.8806, d15, None),  # 15
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=33.41)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
