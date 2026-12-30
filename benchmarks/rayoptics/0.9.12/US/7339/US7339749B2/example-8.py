"""Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.69 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.08, 5.56, 1.94),
    2: (6.77, 10.33, 1.65),
    3: (2.59, 17.91, 1.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-17.705, -7.27267e-05, -8.24112e-06, 7.9439e-08, 8.8809e-10, 0.0),
    4: (0.0, -0.000644514, 1.98569e-06, -2.56686e-07, 1.44795e-08, -3.41244e-10),
    6: (2.651, -0.000450048, -8.11323e-05, 2.5001e-06, 0.0, 0.0),
    7: (9.035, 0.00074629, -7.81287e-05, 5.71733e-06, 0.0, 0.0),
    12: (0.0, 0.000335417, -7.88925e-06, 2.0034e-07, -8.39908e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (52.387, 0.8, 1.83481),  # 1
        (6.6, 1.9, None),
        (18.65, 2.25, 2.0017),
        (49.64, d4, None),
        (0.0, 0.52, None),  # 5
        (12.288, 2.1, 1.58913),
        (-12.431, 0.1, None),
        (4.7, 2.0, 1.60311),
        (7.433, 0.7, 1.84666),
        (3.471, d10, None),  # 10
        (590.423, 2.2, 1.52542),
        (-9.819, d12, None),
        (0.0, 0.96, 1.54771),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.79, None),  # 16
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
