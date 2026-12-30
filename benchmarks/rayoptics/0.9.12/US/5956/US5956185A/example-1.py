"""Zoom lens, 10 elements, 39.105 to 86.988 mm, f/2.9 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (5.3021, 15.6321, 7.497),
    2: (18.8355, 1.0, 52.069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-38.39082604, 5.44261227e-05, 3.026266984e-08, 1.592650344e-09, -3.490673624e-12),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-29.337, 2.0, 1.84666),  # 1
        (-44.822, 0.1, None),
        (955.2, 2.24, 1.56907),
        (-35.205, d4, None),
        (-26.633, 0.8, 1.63854),  # 5
        (10.233, 3.83, 1.81474),
        (84.706, 3.01, None),
        (168.981, 5.5, 1.64),
        (-30.203, 0.12, None),
        (-93.125, 4.64, 1.56907),  # 10
        (-11.685, 1.21, 1.84666),
        (-19.154, d12, None),
        (-116.015, 2.21, 1.84666),
        (-40.535, 0.12, None),
        (-304.332, 1.2, 1.63854),  # 15
        (42.413, 7.59, None),
        (-20.07, 1.2, 1.7725),
        (-58.834, d18, None),  # 18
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
print(json.dumps(out))
