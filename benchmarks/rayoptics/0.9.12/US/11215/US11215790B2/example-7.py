"""Zoom lens, 11 elements, 1 to 3.943 mm, f/1.87 to 2.85. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d9, d18, d20, d22
    1: (0.535702, 0.0552, 1.874, 0.4644, 0.5109, 0.2363),
    2: (0.775084, 0.7859, 0.7295, 0.6498, 0.4708, 0.6697),
    3: (1.38205, 1.7626, 0.221, 1.0475, 0.1933, 1.2964),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0019047, -0.0035909, 0.0031539, -0.001524),
    5: (-4.5417, 0.39833, -0.31316, 0.35521, -0.14261),
    11: (0.0, -0.013066, 0.006191, 0.0, 0.0),
    12: (0.0, 0.093778, -0.030825, 0.0, 0.0),
    17: (0.0, -0.030383, 0.055197, 0.5172, 0.0),
    19: (0.0, -0.056503, -0.13308, 0.14892, 0.0),
    20: (0.0, 0.022515, -0.2585, 0.19342, 0.0),
    21: (0.0, 0.058433, -0.14607, 0.045339, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.6173, 0.1105, 1.94595),  # 1
        (2.7628, 0.4585, 1.755),
        (54.6358, d3, None),
        (38.9382, 0.0994, 1.85135),
        (1.1252, 0.5137, None),  # 5
        (-4.2898, 0.0773, 1.72916),
        (3.8889, 0.011, None),
        (2.1649, 0.2209, 1.94595),
        (9.5995, d9, None),
        (0.0, 0.0552, None),  # 10
        (1.1867, 0.3701, 1.7433),
        (-7.3091, 0.1105, None),
        (2.7618, 0.2486, 1.48749),
        (-2.6936, 0.0552, 1.80518),
        (1.2031, 0.1657, None),  # 15
        (3.9463, 0.2541, 1.62263),
        (-5.2112, 0.0, None),
        (0.0, d18, None),
        (2.0922, 0.3038, 1.6935),
        (-5.2062, d20, None),  # 20
        (-3.9412, 0.0773, 1.6968),
        (5.1429, d22, None),
        (0.0, 0.0519, 1.5168),
        (0.0, 0.05, None),
        (0.0, 0.0773, 1.5168),  # 25
        (0.0, 0.1, None),  # 26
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
lens = build(table, epd=epd, angle=43.3018)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
