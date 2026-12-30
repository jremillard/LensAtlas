"""Zoom lens, 16 elements, 14.28 to 147 mm, f/3.65 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d6, d16, d22, d29
    1: (3.91233, 0.7, 21.69, 8.69, 0.1),
    2: (5.50109, 9.57, 12.03, 3.3, 13.63),
    3: (8.86434, 26.07, 7.18, 0.89, 27.85),
    4: (14.7705, 47.13, 4.38, 0.38, 34.67),
    5: (25.0853, 59.32, 0.9, 0.1, 43.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-92.354, 4.21545e-05, -1.26291e-07, 3.13014e-10, -4.66794e-13),
    23: (0.105, -1.30987e-05, -8.36294e-08, -1.40926e-10, 3.72496e-12),
    24: (-189.705, -1.64354e-05, -2.96768e-07, 1.54547e-09, 1.88779e-12),
    29: (-85.536, 3.16927e-05, 8.39061e-07, -2.83567e-09, 1.48768e-11),
}  # fmt: skip


def rows(d6, d16, d22, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (67.827, 1.55, 1.85026),  # 1
        (50.005, 0.15, None),
        (49.486, 7.9, 1.43875),
        (2503.136, 0.15, None),
        (63.417, 4.2, 1.497),  # 5
        (202.259, d6, None),
        (88.406, 0.08, 1.5194),
        (68.288, 1.4, 1.883),
        (12.046, 6.89, None),
        (-22.888, 1.2, 1.43875),  # 10
        (20.618, 0.1, None),
        (19.429, 5.0, 1.6398),
        (-41.58, 3.46, None),
        (-20.885, 1.3, 1.6968),
        (1358.863, 1.45, 1.75211),  # 15
        (-67.178, d16, None),
        (0.0, 1.52, None),
        (32.147, 3.4, 1.4965),
        (-38.977, 0.15, None),
        (25.2, 4.7, 1.51742),  # 20
        (-23.274, 1.0, 1.816),
        (37.095, d22, None),
        (16.864, 3.6, 1.4965),
        (137.532, 0.15, None),
        (47.71, 2.7, 1.53172),  # 25
        (-171.062, 0.15, None),
        (-1597.028, 1.1, 1.883),
        (17.549, 5.7, 1.4965),
        (-61.762, d29, None),
        (0.0, 4.57, 1.51633),  # 30
        (0.0, 31.02, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
lens = build(table, epd=epd, angle=38.955)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
