"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.37 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d28, d34
    1: (3.11869, 1.3, 23.2, 3.3465, 10.8061, 0.492098),
    2: (5.90769, 14.1157, 11.4527, 1.9639, 23.8111, 0.490421),
    3: (12.4777, 29.5282, 5.5687, 1.4352, 34.7874, 0.493715),
    4: (18.0286, 34.6555, 2.8, 1.3, 38.2526, 0.500683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.1109, -3.1862e-05, -5.4887e-07, 9.3504e-09, -1.8962e-10),
    21: (10.0, -2.573e-05, -7.916e-07, 9.1322e-09, -5.5758e-11),
    23: (10.0, 0.00022123, 1.2734e-06, -1.4347e-08, 2.5712e-10),
}  # fmt: skip


def rows(d5, d13, d21, d28, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (57.8992, 1.2, 1.84666),  # 1
        (37.8485, 5.4, 1.497),
        (455.0569, 0.5, None),
        (45.1853, 3.21, 1.6779),
        (200.0894, d5, None),  # 5
        (76.007, 1.2, 1.80139),
        (9.7908, 4.58, None),
        (-28.426, 0.85, 1.788),
        (36.7782, 0.3, None),
        (21.7223, 3.17, 1.8081),  # 10
        (-30.7063, 0.61, None),
        (-19.7864, 0.85, 1.755),
        (946.9644, d13, None),
        (0.0, 0.5, None),
        (15.3993, 2.61, 1.603),  # 15
        (-37.6383, 0.1, None),
        (19.0098, 3.49, 1.497),
        (-19.0508, 1.5, 1.883),
        (47.494, 1.62, None),
        (-16.0939, 1.0, 1.80139),  # 20
        (-37.0133, d21, None),
        (18.5418, 4.0, 1.61881),
        (-28.5379, 0.86, None),
        (67.2548, 3.0, 1.603),
        (-13.3315, 1.2, 1.755),  # 25
        (13.0827, 1.71, None),
        (16.2368, 3.0, 1.5168),
        (-110.0854, d28, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),  # 30
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
        (0.0, d34, None),  # 34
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=40.325)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
print(json.dumps(out))
