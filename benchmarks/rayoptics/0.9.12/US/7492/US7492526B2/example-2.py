"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.2377, 21.67697, 4.18727, 4.00252, 2.896229),
    2: (27.99786, 5.70032, 8.85304, 7.21263, 2.8963),
    3: (32.49665, 0.99999, 22.00146, 2.29346, 2.896406),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.2676, -9.0248e-07, -1.6464e-08),
    13: (-1.3579, -6.659e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (97.7573, 1.3, 1.90366),  # 1
        (36.7384, 4.3, 1.49782),
        (-190.3772, 0.1, None),
        (36.1073, 3.4, 1.748099),
        (306.2555, d5, None),  # 5
        (-164.227, 1.0, 1.883),
        (6.5948, 2.7, None),
        (-17.7691, 1.0, 1.816),
        (80.2761, 0.2, None),
        (18.4709, 2.0, 1.84666),  # 10
        (-32.9487, d11, None),
        (0.0, 0.5, None),
        (12.7903, 2.0, 1.58313),
        (287.5849, 0.1, None),
        (7.9468, 2.4, 1.49782),  # 15
        (-94.1409, 2.3, None),
        (-62.1235, 1.0, 2.00069),
        (7.2193, 1.0, None),
        (24.9941, 1.5, 1.85026),
        (-22.8323, d20, None),  # 20
        (12.8103, 1.7, 1.49782),
        (54.7803, d22, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
