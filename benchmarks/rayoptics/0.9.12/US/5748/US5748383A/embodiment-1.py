"""Zoom lens, 12 elements, 30.9 to 147.833 mm, f/4.28 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d16, d22
    1: (1.3329, 7.2489, 3.4992, 18.1965, 7.5727),
    2: (11.7434, 3.9698, 4.1256, 10.4219, 27.071515),
    3: (22.1481, 2.0599, 4.9212, 4.7835, 51.695957),
    4: (27.2882, 1.8177, 5.2106, 1.8177, 69.732886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.6042, 4.7314e-06, -3.61077e-07, -5.45939e-09, 2.94834e-10),
    16: (-0.2817, 5.14723e-05, 1.96845e-07, -1.73463e-08, 3.96586e-10),
}  # fmt: skip


def rows(d3, d8, d11, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (41.5078, 5.4529, 1.48749),  # 1
        (-55.2266, 1.3329, 1.84666),
        (-113.7644, d3, None),
        (-74.5157, 0.9694, 1.8042),
        (14.7591, 3.4674, None),  # 5
        (19.1638, 4.2412, 1.71736),
        (-21.9421, 0.9694, 1.835),
        (96.1461, d8, None),
        (139.1311, 1.8176, 1.6228),
        (-25.7561, 1.2118, None),  # 10
        (0.0, d11, None),
        (-13.4641, 2.4235, 1.48749),
        (-11.1444, 0.9694, 1.84666),
        (-25.4463, 0.1212, None),
        (50.7008, 3.0294, 1.5168),  # 15
        (-12.5596, d16, None),
        (-79.9123, 3.1162, 1.80518),
        (-23.2642, 0.1212, None),
        (-53.8623, 1.2118, 1.7725),
        (186.7832, 5.2044, None),  # 20
        (-14.3495, 1.4541, 1.835),
        (-63.8978, d22, None),  # 22
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
