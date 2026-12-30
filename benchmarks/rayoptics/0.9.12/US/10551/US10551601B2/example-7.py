"""Zoom lens, 10 elements, 1 to 2.23 mm, f/1.85 to 2.81. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d14, d17, d19
    1: (0.540541, 2.70737, 0.08955, 0.46196, 0.83986),
    2: (0.608333, 1.47742, 0.44531, 0.53835, 0.77842),
    3: (0.793594, 0.46339, 1.01706, 0.47206, 0.84998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.138024, 0.0605393, -0.0161893, 0.0),
    2: (-0.5047, -0.116727, -0.0294793, 0.0154379, -0.0227592),
    3: (0.0, -0.0090641, -0.0632774, 0.0707144, 0.0),
    4: (0.0, -0.026098, -0.0423139, 0.08783, -0.0267685),
    8: (0.0, -0.0318339, 0.0030804, 0.00507463, -0.00324715),
    9: (0.0, 0.0426824, 0.00547004, 0.0, 0.0),
    17: (0.0, 0.0283947, 0.0297098, -0.0857895, 0.0),
    18: (0.0, 0.0150043, 0.0220033, -0.00959971, 0.0),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (2.0842, 0.0895, 1.6968),  # 1
        (0.8578, 0.6965, None),
        (-3.2981, 0.0895, 1.59201),
        (67.1703, 0.0253, None),
        (2.3534, 0.2184, 1.92286),  # 5
        (3.8951, d6, None),
        (0.0, 0.056, None),
        (1.4438, 0.4477, 1.7725),
        (-6.4742, 0.0728, None),
        (2.2805, 0.263, 1.49782),  # 10
        (-8.3399, 0.0672, 1.72825),
        (1.0551, 0.2864, None),
        (2.6228, 0.3685, 1.49782),
        (-1.967, d14, None),
        (5.1461, 0.1254, 1.83481),  # 15
        (7.0228, 0.0672, 1.7433),
        (1.3713, d17, None),
        (3.5373, 0.2988, 1.8208),
        (-7.3787, d19, None),
        (0.0, 0.0526, 1.5168),  # 20
        (0.0, 0.0168, None),
        (0.0, 0.0784, 1.5168),
        (0.0, 0.1567, None),  # 23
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=41.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
