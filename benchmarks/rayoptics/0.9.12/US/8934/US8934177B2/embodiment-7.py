"""Zoom lens, 15 elements, 16.4801 to 77.6006 mm, f/3.60547 to 5.76888. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d15, d19, d24, d26
    1: (4.57086, 1.0, 27.1226, 1.6847, 3.1, 15.3208, 14.949485),
    2: (7.23176, 15.1946, 11.7665, 2.8462, 7.3015, 11.1194, 14.949232),
    3: (13.4516, 27.2215, 1.0011, 1.5847, 12.1185, 6.3028, 14.948664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.7974e-06, -7.72513e-10, 0.0, 0.0),
    7: (0.0, 8.95817e-06, -1.69053e-07, 2.7998e-09, -1.91853e-11),
    15: (0.0, 9.04034e-05, 2.64355e-07, 1.05251e-09, 1.55268e-11),
    17: (0.0, -9.397e-06, 3.07229e-07, -1.73352e-08, 3.49429e-10),
    26: (0.0, 1.13537e-05, -4.86506e-08, 2.04889e-11, 3.98788e-13),
}  # fmt: skip


def rows(d4, d10, d15, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.4784, 1.2, 1.84666),  # 1
        (29.8535, 8.7347, 1.72916),
        (-512.6669, 0.1558, 1.5134),
        (-304.5243, d4, None),
        (-397.8613, 0.95, 1.91082),  # 5
        (12.4001, 4.0782, None),
        (-36.8354, 1.2, 1.694),
        (29.8226, 0.15, None),
        (21.4226, 2.4453, 1.94595),
        (152.7599, d10, None),  # 10
        (13.3786, 2.9743, 1.68893),
        (93.1307, 0.15, None),
        (26.7101, 0.6, 1.90366),
        (9.7675, 3.188, 1.5067),
        (182.2093, d15, None),  # 15
        (0.0, 3.5, None),
        (31.4085, 3.1759, 1.587),
        (-10.0847, 0.5, 1.84666),
        (-17.9639, d19, None),
        (84.6386, 0.6, 1.91082),  # 20
        (13.831, 2.2255, None),
        (-10.4918, 0.5, 1.7725),
        (-298.9475, 3.1856, 1.7495),
        (-12.1238, d24, None),
        (22.3049, 5.3083, 1.5067),  # 25
        (-197.8531, d26, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=36.5829)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=16.3174)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.5852)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
