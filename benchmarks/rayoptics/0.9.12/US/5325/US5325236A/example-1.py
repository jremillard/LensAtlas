"""Zoom lens, 14 elements, 14.4 to 19.07 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.72  # no value depends on it

POSITIONS = {  # d4, d11, d25
    1: (1.0, 10.5, 41.27833),
    2: (2.99, 4.61, 45.17481),
    3: (3.44, 0.26, 49.08154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.2297e-05, -6.00163e-10, -9.79776e-12, 1.89956e-14),
    23: (0.0, 1.08433e-05, -2.77037e-08, 2.87016e-10, -1.85195e-13),
}  # fmt: skip


def rows(d4, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (53.624, 3.1, 1.6968),  # 1
        (27.052, 11.13, None),
        (83.794, 8.19, 1.60311),
        (120.653, d4, None),
        (74.716, 1.3, 1.6968),  # 5
        (16.727, 10.28, None),
        (-54.927, 1.27, 1.6968),
        (30.725, 5.9, 1.64769),
        (-344.99, 0.2, None),
        (36.552, 1.9, 1.7725),  # 10
        (56.139, d11, None),
        (40.595, 9.47, 1.56732),
        (-12.653, 1.42, 1.804),
        (-17.037, 1.77, None),
        (-13.988, 0.9, 1.804),  # 15
        (-35.334, 0.9, None),
        (0.0, 0.9, None),
        (62.79, 9.6, 1.65426),
        (-9.55, 2.27, 1.64769),
        (257.362, 0.76, None),  # 20
        (-73.462, 0.78, 1.84666),
        (27.787, 5.36, 1.51633),
        (-15.393, 0.1, None),
        (130.763, 1.98, 1.7725),
        (-99.43, d25, None),  # 25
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
