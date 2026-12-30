"""Zoom lens, 6 elements, 5.43 to 10.34 mm, f/2.88 to 3.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (12.05, 2.22, 6.0, 0.9351442),
    2: (6.12, 2.84, 7.66, 0.9343647),
    3: (2.33, 3.05, 9.73, 0.935463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.26263, 0.00259377, -5.89036e-05, 1.17539e-06, -4.95432e-09),
    6: (-0.0456915, -0.000260002, -1.5488e-05, -6.2798e-06, 4.305e-07),
    9: (0.0, 0.00234846, 0.000350345, -9.80826e-05, 1.42504e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (116.419, 1.2, 1.80238),  # 1
        (4.201, 1.44, None),
        (7.675, 1.6, 1.84666),
        (28.541, d4, None),
        (0.0, 0.7, None),  # 5
        (4.413, 2.0, 1.7433),
        (-25.261, 0.2, None),
        (273.988, 0.7, 1.83243),
        (4.671, d9, None),
        (70.604, 1.2, 1.603112),  # 10
        (-8.797, d11, None),
        (0.0, 2.5, 1.51633),
        (0.0, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
