"""Zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.09 to 5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d22, d29, d35
    1: (3.40129, 1.3, 18.4655, 4.5056, 14.8166, 0.500177),
    2: (6.17716, 12.8162, 8.0479, 2.8181, 29.2033, 0.500139),
    3: (12.8205, 30.2193, 3.3238, 1.7954, 42.1507, 0.500038),
    4: (18.1201, 35.9709, 1.3, 1.3, 46.7791, 0.500095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 1.3146e-05, -1.0696e-07, 1.6163e-10, 1.3273e-14),
    22: (-1.5287, -9.7684e-05, -7.5194e-07, 1.0715e-08, -8.3651e-11),
    24: (10.0, 0.00020568, 4.2479e-07, -1.2045e-08, 1.0677e-10),
}  # fmt: skip


def rows(d5, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (62.9234, 1.2, 1.84666),  # 1
        (41.4487, 4.3, 1.497),
        (-1095.0606, 0.5, None),
        (50.3782, 2.65, 1.64),
        (210.9338, d5, None),  # 5
        (250.0, 0.15, 1.55389),
        (220.8785, 1.2, 1.816),
        (10.5756, 3.58, None),
        (-42.1978, 0.85, 1.816),
        (19.2084, 0.1, None),  # 10
        (16.8043, 3.45, 1.84666),
        (-32.5573, 0.3, None),
        (-32.6346, 0.85, 1.755),
        (47.6411, d14, None),
        (0.0, 0.5, None),  # 15
        (16.3033, 2.45, 1.60311),
        (-31.1607, 0.1, None),
        (33.1851, 2.45, 1.497),
        (-15.5536, 0.8, 1.883),
        (325.4851, 1.55, None),  # 20
        (-14.2228, 1.0, 1.80139),
        (-30.6056, d22, None),
        (16.2509, 3.5, 1.61881),
        (-36.1517, 0.5, None),
        (21.4327, 3.0, 1.603),  # 25
        (-20.2471, 0.9, 1.7725),
        (13.6451, 1.3, None),
        (-169.7512, 2.0, 1.48749),
        (-20.6001, d29, None),
        (0.0, 1.0, 1.5168),  # 30
        (0.0, 1.5, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
        (0.0, d35, None),  # 35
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
lens = build(table, epd=epd, angle=40.375)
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
print(json.dumps(out))
