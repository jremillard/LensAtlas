"""Zoom lens, 7 elements, 4.1 to 23.7 mm, f/2.52 to 6.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62698, 16.99, 1.74, 2.48, 3.77),
    2: (2.77916, 4.31, 5.82, 6.64, 3.1),
    3: (3.52155, 0.5, 12.81, 10.09, 0.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.87561e-05, -8.26858e-06, 1.28195e-07, -6.35e-10),
    2: (-0.762, 0.000384815, -1.0652e-05, -9.12385e-08, 0.0),
    3: (0.0, 0.000412216, 0.0, 0.0, 0.0),
    4: (0.0, -5.82024e-05, 1.30871e-06, -4.04389e-07, 1.02861e-08),
    6: (-0.395, 0.000207144, -7.90379e-06, 5.78208e-07, 0.0),
    9: (-0.674, -0.000757817, 5.60996e-05, 0.0, 0.0),
    10: (0.0, -0.000140025, 3.26707e-05, 7.86476e-07, 0.0),
    12: (0.0, 0.000627334, -1.10246e-05, 0.0, 0.0),
    14: (0.0, 0.000938294, -1.85385e-05, 4.66428e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-40.985, 0.45, 1.7432),  # 1
        (5.175, 1.3, None),
        (11.586, 2.0, 1.63493),
        (389.892, d4, None),
        (0.0, 0.1, None),  # 5
        (4.755, 1.99, 1.7432),
        (54.818, 0.35, 1.68893),
        (4.194, 0.47, None),
        (6.642, 1.9, 1.497),
        (-13.548, d10, None),  # 10
        (13.288, 0.5, 1.53071),
        (6.628, d12, None),
        (-41.749, 1.8, 1.53071),
        (-6.757, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 18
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=49.255)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
