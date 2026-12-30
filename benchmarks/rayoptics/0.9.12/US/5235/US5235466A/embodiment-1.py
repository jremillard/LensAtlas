"""Zoom lens, 10 elements, 6.141 to 60.41 mm, f/1.66 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d18, d21
    1: (1.0, 20.353, 8.217, 2.0, 0.777266),
    2: (14.42, 6.933, 3.528, 6.689, 0.778512),
    3: (18.699, 2.654, 8.217, 2.0, 0.780878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.182753, -7.71224e-07, -4.53823e-07, -7.59748e-09, -1.10345e-09, -3.11441e-12, 2.89657e-13),
    12: (25.0365, 4.37245e-05, -6.89727e-07, -5.99825e-09, -9.23199e-10, -1.51937e-11, 4.96766e-13),
    15: (-41.0808, 4.56805e-05, 2.86433e-07, -1.76905e-08, -1.578e-10, -1.61784e-11, 4.47078e-13),
    16: (-3.944, 0.000120599, 2.14525e-06, -1.15852e-09, -8.00072e-10, 5.30929e-12, 1.27422e-13),
}  # fmt: skip


def rows(d5, d10, d12, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (39.204, 1.0, 1.80518),  # 1
        (21.203, 6.6, 1.58913),
        (-80.781, 0.15, None),
        (18.777, 2.2, 1.60311),
        (31.043, d5, None),  # 5
        (31.043, 0.7, 1.7725),
        (7.732, 2.8, None),
        (-9.331, 0.7, 1.7725),
        (7.829, 2.8, 1.84666),
        (-641.47, d10, None),  # 10
        (18.662, 3.0, 1.60602),
        (-63.686, d12, None),
        (-15.127, 0.7, 1.80518),
        (-348.242, 0.15, None),
        (47.924, 2.4, 1.51565),  # 15
        (-18.252, 0.15, None),
        (38.878, 3.6, 1.48749),
        (-11.603, d18, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.4, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
