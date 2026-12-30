"""Zoom lens, 10 elements, 1 to 2.77 mm, f/3.39 to 5.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d6, d16, d18, d20
    1: (0.294985, 1.85061, 0.4329, 0.47104, 0.38777),
    2: (0.368675, 0.91855, 0.40719, 0.70238, 0.69622),
    3: (0.464765, 0.13347, 0.34254, 1.28429, 1.4721),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.4448, 0.0182699, 0.0451869),
    7: (-0.7748, 0.0423003, 0.0315591),
    8: (0.0, -0.00749496, 0.0),
    14: (0.0, 0.0727866, 0.0),
    19: (0.0, -0.00158968, 0.0135218),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (2.7607, 0.0859, 1.8061),  # 1
        (0.7655, 0.5706, None),
        (-5.988, 0.0675, 1.58913),
        (7.5124, 0.0123, None),
        (1.7607, 0.2147, 1.80809),  # 5
        (5.0958, d6, None),
        (0.8712, 0.1718, 1.58913),
        (-7.6237, 0.0123, None),
        (0.0, 0.135, None),
        (0.8747, 0.227, 1.52249),  # 10
        (-1.9759, 0.0491, 1.801),
        (0.6513, 0.0982, None),
        (4.908, 0.092, 1.58913),
        (-8.9252, 0.0307, None),
        (4.908, 0.135, 1.48749),  # 15
        (-2.165, d16, None),
        (6.135, 0.0613, 1.58913),
        (2.1027, d18, None),
        (3.0675, 0.1595, 1.58913),
        (8.9701, d20, None),  # 20
        (0.0, 0.0429, 1.5168),
        (0.0, 0.092, None),
        (0.0, 0.0429, 1.5168),
        (0.0, 0.0307, None),  # 24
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
lens = build(table, epd=epd, angle=43.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
