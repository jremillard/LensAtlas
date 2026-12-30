"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.18 to 5.68. RayOptics 0.9.12.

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
    1: (3.30503, 1.3, 19.9386, 5.2833, 13.7275, 0.501889),
    2: (6.86927, 16.8655, 9.2815, 3.0201, 28.4376, 0.506382),
    3: (13.41, 30.5201, 5.0464, 1.9339, 38.117, 0.504925),
    4: (18.8539, 35.2254, 2.8, 1.3, 42.9973, 0.499021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.2513, -2.8152e-05, -3.3418e-07, 2.6785e-09, -6.2585e-11),
    21: (-9.1884, -0.00011709, -2.7202e-07, 3.7029e-09, -3.6895e-11),
    23: (10.0, 0.00016447, 3.6576e-07, -8.5004e-09, 7.8148e-11),
}  # fmt: skip


def rows(d5, d13, d21, d28, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (68.5605, 1.2, 1.84666),  # 1
        (42.3599, 5.11, 1.497),
        (-444.2837, 0.5, None),
        (49.2462, 3.14, 1.6779),
        (211.3759, d5, None),  # 5
        (217.0511, 1.0, 1.80139),
        (11.7077, 3.76, None),
        (-56.0613, 0.85, 1.788),
        (23.4667, 0.3, None),
        (17.489, 3.65, 1.8081),  # 10
        (-30.9442, 0.47, None),
        (-22.6021, 0.85, 1.755),
        (29.9374, d13, None),
        (0.0, 0.5, None),
        (16.2836, 2.6, 1.58313),  # 15
        (-29.624, 0.1, None),
        (36.7304, 2.64, 1.497),
        (-14.3984, 0.8, 1.883),
        (662.0052, 1.2, None),
        (-15.4752, 1.0, 1.8061),  # 20
        (-27.0212, d21, None),
        (16.8744, 4.0, 1.61881),
        (-38.8949, 0.98, None),
        (27.5037, 3.16, 1.603),
        (-18.8331, 0.9, 1.7725),  # 25
        (14.4567, 2.44, None),
        (1455.0177, 2.08, 1.5168),
        (-23.787, d28, None),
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
lens = build(table, epd=epd, angle=40.3)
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
