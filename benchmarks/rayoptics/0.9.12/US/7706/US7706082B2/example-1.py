"""Zoom lens, 9 elements, 6.19 to 59.17 mm, f/3.4 to 5.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16
    1: (1.82059, 0.42, 15.15, 3.19, 5.56),
    2: (2.56, 5.59, 11.65, 9.94, 4.35),
    3: (4.15584, 10.65, 8.85, 13.35, 4.23),
    4: (6.32904, 14.99, 5.53, 17.77, 4.01),
    5: (9.89465, 18.51, 1.79, 20.34, 3.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.6639e-06, 2.45442e-09, -5.20696e-11, 0.0),
    4: (0.0, -5.97566e-05, 1.06956e-06, 7.25717e-08, -1.2815e-09),
    5: (0.872, 0.000138127, 8.41991e-06, -1.79172e-07, 1.55041e-08),
    8: (0.0, -0.000434213, -5.44693e-06, 1.98968e-07, -7.67121e-09),
    10: (0.0, -0.000541691, 8.07223e-06, -8.66528e-07, 3.04638e-07),
    11: (0.0, 0.000694786, 3.34028e-05, -1.71747e-06, 5.44508e-07),
    16: (0.0, 3.01173e-05, -7.6111e-06, 3.34259e-07, -4.98513e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (34.512, 0.8, 1.92286),  # 1
        (22.705, 2.85, 1.7725),
        (-92.631, d3, None),
        (-65.74, 0.8, 1.83481),
        (9.778, 1.44, None),  # 5
        (75.378, 1.96, 1.94595),
        (-17.222, 0.8, 1.83481),
        (21.226, d8, None),
        (0.0, 0.3, None),
        (5.101, 2.31, 1.497),  # 10
        (-20.661, 0.1, None),
        (6.489, 1.51, 1.7725),
        (7.268, 0.8, 2.00068),
        (3.697, d14, None),
        (41.6, 2.32, 1.7433),  # 15
        (-18.336, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 20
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
lens = build(table, epd=epd, angle=35.765)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
