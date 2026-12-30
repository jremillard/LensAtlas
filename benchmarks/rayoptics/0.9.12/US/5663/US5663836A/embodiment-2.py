"""Zoom lens, 4 elements, 35 to 70 mm, f/5.42 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9
    1: (24.654, 44.4),
    2: (12.199, 54.9),
    3: (3.395, 69.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0049, 4.3429e-06, -1.3506e-10, -2.9536e-11, 0.0),
    2: (0.1585, -5.6237e-06, 3.828e-08, -5.1975e-10, 0.0),
    6: (-0.0535, 2.384e-06, 5.619e-08, 1.583e-09, 7.1618e-12),
    8: (0.6434, -0.00012066, -2.6085e-07, -3.9344e-08, 4.3534e-10),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (163.667, 1.77, 1.695),  # 1
        (16.978, 6.7, None),
        (22.048, 3.0, 1.80518),
        (31.985, d4, None),
        (0.0, 1.0, None),  # 5
        (11.995, 10.3, 1.497),
        (-551.568, 2.34, None),
        (-55.111, 2.0, 1.76182),
        (141.75, d9, None),  # 9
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
print(json.dumps(out))
