"""Infrared zoom lens, 4 elements, 14.04 to 39.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (7.301, 43.869, 17.313, 2.085, 18.0),
    2: (28.696, 22.483, 18.399, 0.999, 18.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.1838, 2.75556e-07, 9.8798e-12, 0.0, 0.0),
    2: (1.4786, 5.01545e-07, -2.51984e-11, 0.0, 0.0),
    3: (-95.5812, 1.37883e-06, 1.84308e-08, -2.83851e-11, 0.0),
    4: (7.1703, -2.05051e-06, 2.77221e-08, -4.1847e-11, 0.0),
    5: (-12.4441, 7.56237e-06, -2.62165e-07, 5.85605e-10, -4.08946e-12),
    6: (-14.6415, -1.38618e-05, -1.93711e-07, -8.13217e-11, 6.51028e-13),
    7: (-37.7911, 8.23957e-06, -1.68832e-07, -1.6372e-10, -1.18666e-13),
    8: (99.282, 2.79145e-06, -1.83138e-07, 8.70962e-11, 0.0),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (104.8085, 6.0, 4.0032),  # 1
        (226.6959, d2, None),
        (-367.6765, 3.0, 4.0032),
        (76.9632, d4, None),
        (34.4767, 4.0, 4.0032),  # 5
        (41.0586, d6, None),
        (75.9689, 3.0, 4.0032),
        (4791.8361, d8, None),
        (0.0, 1.0, 4.0032),
        (0.0, d10, None),  # 10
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
