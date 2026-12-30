"""Zoom lens, 10 elements, 4.4 to 17.65 mm, f/1.87 to 2.72. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19, d23
    1: (2.34853, 0.50284, 18.04769, 3.76806, 2.6864, 0.59985),
    2: (3.16524, 3.52919, 11.16843, 4.21112, 4.02867, 0.599817),
    3: (4.4818, 8.27342, 5.73233, 5.45801, 5.71517, 0.599727),
    4: (6.48399, 14.70383, 2.28794, 8.27788, 6.84991, 0.599604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.6035e-05, -2.5424e-06, 9.1134e-08, -3.7708e-09),
    11: (0.0, -0.00013533, 5.1224e-07, 0.0, 0.0),
    12: (0.0, 0.00018334, 7.9991e-07, 0.0, 0.0),
    18: (0.0, -2.7437e-05, 1.6751e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (35.2956, 0.8, 1.92286),  # 1
        (22.6544, 3.7, 1.882997),
        (190.7999, d3, None),
        (67.6303, 0.8, 1.8061),
        (6.3565, 4.7, None),  # 5
        (-13.5784, 0.5, 1.729157),
        (228.2242, 0.4, None),
        (27.0911, 1.9, 1.94595),
        (-95.0914, d9, None),
        (0.0, 0.3, None),  # 10
        (8.4701, 2.6, 1.59201),
        (-25.7686, 0.2, None),
        (8.2954, 2.6, 1.754999),
        (-20.1046, 0.5, 1.90366),
        (5.5755, 1.5, None),  # 15
        (-1000.0, 1.4, 1.49782),
        (-12.9328, d17, None),
        (12.1411, 1.7, 1.59201),
        (40.9199, d19, None),
        (0.0, 0.21, 1.51633),  # 20
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d23, None),  # 23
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
lens = build(table, epd=epd, angle=44.5975)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
