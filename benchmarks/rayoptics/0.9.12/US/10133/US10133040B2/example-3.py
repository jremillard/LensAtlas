"""Zoom lens, 11 elements, 1 to 2.822 mm, f/3.58 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19, d21
    1: (0.279398, 0.0301, 0.67781, 0.11854, 0.55912, 0.42708),
    2: (0.365053, 0.25772, 0.30314, 0.09576, 0.49568, 0.93318),
    3: (0.486271, 0.62245, 0.09948, 0.07388, 1.18643, 1.0778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.24187, -2.276, 25.912, -109.07),
    7: (0.0, 0.63257, -0.61931, 7.8691, 0.0),
    11: (0.0, 0.59853, 1.7723, 5.9018, 37.762),
    12: (0.0, 0.99096, -1.4495, 0.0, 0.0),
    17: (0.0, 2.3005, 6.4907, 0.0, 0.0),
    18: (0.0, 12.244, -223.25, 2748.9, -17961.0),
    19: (0.0, 11.244, -198.61, 2243.3, -12878.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (3.4055, 0.0291, 1.92286),  # 1
        (1.8706, 0.1054, 1.883),
        (-8.6752, d3, None),
        (4.2131, 0.0364, 1.816),
        (0.6642, 0.2, None),  # 5
        (-1.0612, 0.0727, 1.618),
        (7.2726, 0.0364, None),
        (0.9209, 0.0621, 1.92286),
        (1.6374, d9, None),
        (0.0, 0.0545, None),  # 10
        (0.6296, 0.1084, 1.6972),
        (-7.0731, 0.0036, None),
        (0.8007, 0.1091, 1.496997),
        (-1.3105, 0.0364, 1.903658),
        (1.3795, 0.1091, None),  # 15
        (3.6363, 0.0727, 1.59319),
        (-0.7884, d17, None),
        (-0.7782, 0.0545, 1.58913),
        (1.0909, d19, None),
        (1.2692, 0.1455, 1.618),  # 20
        (3.6363, d21, None),
        (0.0, 0.0255, 1.5168),
        (0.0, 0.0545, None),
        (0.0, 0.0255, 1.5168),
        (0.0, 0.0182, None),  # 25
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
lens = build(table, epd=epd, angle=29.0182)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
