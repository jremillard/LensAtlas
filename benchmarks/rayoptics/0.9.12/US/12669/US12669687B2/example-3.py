"""Zoom lens, 14 elements, 28.8 to 68.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d2, d9, d16, d21, d23, d26
    1: (10.0, 0.85, 18.11, 6.55, 7.69, 7.19, 13.0),
    2: (17.3611, 14.97, 6.72, 3.38, 4.67, 10.21, 25.41),
    3: (23.8889, 23.52, 2.0, 2.0, 2.88, 12.0, 34.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -5.32077e-06, 7.65017e-09, -4.96809e-11, 1.19886e-12, 0.0),
    14: (0.0, -4.15343e-06, 2.86367e-08, -2.46191e-10, 1.83092e-12, 0.0),
    17: (0.0, -7.75733e-06, 7.82802e-08, -5.6865e-11, -5.97309e-15, 2.47205e-15),
    18: (0.0, 1.98553e-05, 5.79944e-08, 4.9293e-11, -1.42165e-13, 2.87702e-15),
}  # fmt: skip


def rows(d2, d9, d16, d21, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (69.09, 7.4, 1.497),  # 1
        (-803.3, d2, None),
        (121.485, 1.8, 1.59522),
        (22.418, 8.77, None),
        (-134.878, 1.5, 1.6134),  # 5
        (26.095, 4.63, 2.001),
        (103.97, 4.45, None),
        (-39.791, 1.3, 1.53775),
        (-136.339, d9, None),
        (0.0, 1.8, None),  # 10
        (31.872, 3.21, 1.59522),
        (95.837, 2.8, None),
        (74.28, 3.64, 1.58313),
        (-111.093, 3.73, None),
        (-28.556, 1.33, 1.77047),  # 15
        (-84.332, d16, None),
        (58.568, 5.63, 1.58313),
        (-37.26, 0.78, None),
        (1434.05, 1.4, 1.85478),
        (75.53, 7.14, 1.59522),  # 20
        (-29.651, d21, None),
        (139.647, 1.0, 1.7847),
        (27.157, d23, None),
        (-3733.823, 1.6, 1.755),
        (29.164, 5.85, 1.92286),  # 25
        (204.217, d26, None),
        (0.0, 2.0, 1.544),
        (0.0, 1.09, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
lens = build(table, epd=epd, angle=34.92)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
