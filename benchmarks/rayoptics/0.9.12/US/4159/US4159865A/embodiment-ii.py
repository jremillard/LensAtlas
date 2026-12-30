"""Zoom lens, 11 elements, 1 to 1.4774 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.051  # no value depends on it

POSITIONS = {  # d8, d22
    1: (0.84564, 1.523088),
    2: (0.4872, 1.647453),
    3: (0.0214, 1.883743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.029469, 0.0013667, -4.2675e-05, 0.00083883),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (3.31247, 0.10334, 1.62299),  # 1
        (1.01729, 0.53234, None),
        (2.85951, 0.12401, 1.64769),
        (5.63059, 0.02067, None),
        (5.71514, 0.0744, 1.62299),  # 5
        (0.91837, 0.19381, None),
        (1.01447, 0.16948, 1.744),
        (1.77327, d8, None),
        (2.23411, 0.09218, 1.60311),
        (19.2399, 0.0124, None),  # 10
        (1.34674, 0.11161, 1.60311),
        (6.4384, 0.17223, None),
        (0.0, 0.11901, None),
        (2.51286, 0.13173, 1.60311),
        (-2.15943, 0.07998, None),  # 15
        (-0.84421, 0.11574, 1.62007),
        (1.54786, 0.06452, None),
        (-2.5217, 0.04134, 1.80518),
        (6.0344, 0.12401, 1.713),
        (-0.9166, 0.02067, None),  # 20
        (-5.97822, 0.10334, 1.7725),
        (-1.61916, d22, None),  # 22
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
