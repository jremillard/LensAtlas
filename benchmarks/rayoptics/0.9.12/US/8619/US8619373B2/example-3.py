"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.07 to 5.83. RayOptics 0.9.12.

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
    1: (3.42345, 1.3, 18.3381, 4.0, 15.8766, 0.500066),
    2: (4.67422, 7.0203, 12.341, 3.0748, 21.9466, 0.500055),
    3: (8.85529, 21.7084, 5.9452, 1.7579, 35.0784, 0.499939),
    4: (18.3688, 34.3815, 1.3, 0.5, 48.3185, 0.499869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.1144, -4.746e-05, -5.7358e-07, 4.5188e-09, -1.2043e-10),
    21: (-3.1097, -0.00011711, -7.4538e-07, 9.1645e-09, -8.6943e-11),
    23: (-2.4131, 0.00014997, 3.4591e-07, -1.3285e-08, 1.1071e-10),
}  # fmt: skip


def rows(d5, d13, d21, d28, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (60.948, 1.2, 1.92286),  # 1
        (43.6565, 4.3, 1.497),
        (-386.1029, 0.5, None),
        (43.71, 2.65, 1.64),
        (112.1795, d5, None),  # 5
        (54885.392, 1.0, 1.80139),
        (10.5338, 3.58, None),
        (-76.2868, 0.85, 1.816),
        (20.0765, 0.1, None),
        (17.8807, 3.65, 1.8081),  # 10
        (-26.7256, 0.45, None),
        (-23.1129, 0.85, 1.7725),
        (55.6994, d13, None),
        (0.0, 0.5, None),
        (16.2624, 2.45, 1.60311),  # 15
        (-31.8849, 0.1, None),
        (30.4987, 2.55, 1.497),
        (-17.5829, 0.8, 1.883),
        (80.4259, 1.8, None),
        (-12.1903, 1.0, 1.8061),  # 20
        (-20.5989, d21, None),
        (18.0823, 3.5, 1.61881),
        (-29.2315, 0.5, None),
        (27.0281, 3.0, 1.603),
        (-18.4995, 0.9, 1.7725),  # 25
        (15.2175, 1.3, None),
        (-155.5751, 2.0, 1.51633),
        (-18.8809, d28, None),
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
lens = build(table, epd=epd, angle=40.41)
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
