"""Zoom lens, 5 elements, 5.936 to 22.985 mm, f/2.78 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (21.73, 9.91),
    2: (8.89, 15.14),
    3: (2.2, 25.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.361, -9.89818e-05, -3.06132e-11, -1.51826e-07, 2.278e-12),
    6: (-1.662, 0.000933564, 5.03483e-07, 1.84834e-07, 4.02667e-10),
    9: (0.0, 0.000783696, 2.51279e-05, -3.63478e-08, 1.1958e-07),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (35.76, 1.2, 1.788),  # 1
        (5.628, 3.64, None),
        (10.133, 2.2, 1.84666),
        (15.141, d4, None),
        (0.0, -0.95, None),  # 5
        (5.632, 3.3, 1.58313),
        (6.219, 0.8, 1.84666),
        (4.0, 3.45, 1.51633),
        (-45.099, d9, None),
        (0.0, 0.96, 1.54771),  # 10
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 13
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
