"""Optical disc objective with movable collimator, 3 elements, NA 0.606. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 650.0  # nm
STOP = 4
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d6, d7
    1: (5.51, 2.277, 0.5),
    2: (4.54, 2.271, 0.6),
    3: (3.78, 2.258, 0.7),
    4: (1.35, 2.14, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    5: (-0.759018, 0.00131123, 2.39974e-05, -6.00326e-07, 1.49845e-09, 1.19194e-09, -8.33804e-10, -3.6357e-10, -9.18546e-11),
    6: (-28.9545, 0.000504544, 1.34683e-06, -1.10963e-05, -2.16471e-06, -2.39574e-07, 4.79899e-09, 9.88653e-09, -5.23731e-10),
}  # fmt: skip


def rows(d2, d6, d7):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-16.307, 1.5, 1.82793),  # 1
        (26.298, d2, None),
        (106.757, 2.0, 1.82793),
        (-17.203, 2.0, None),
        (2.75, 3.4, 1.49936),  # 5
        (-7.228, d6, None),
        (0.0, d7, 1.57747),
        (0.0, 0.0, None),  # 8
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
