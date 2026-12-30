"""Zoom lens, 6 elements, 18.425 to 28.41 mm, f/3.45 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d7, d11, d20
    1: (4.892, 1.425, 4.068, 3.5),
    2: (3.792, 6.093, 0.5, 3.5),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, 0.00010722, -9.5978e-06),
    18: (0.0, 7.507e-05, -5.0025e-07),
}  # fmt: skip


def rows(d5, d7, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, None),  # 1
        (0.0, 1.0, 1.51633),
        (0.0, 3.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, d5, None),  # 5
        (10.7743, 3.07, 1.51633),
        (20.1979, d7, None),
        (0.0, 9.4002, 1.54869),
        (0.0, 1.2, None),
        (-17.8926, 0.8, 1.883),  # 10
        (18.493, d11, None),
        (0.0, 1.7972, 1.72916),
        (-26.5428, 0.2, None),
        (19.3551, 2.5, 1.72916),
        (-36.2672, 0.2, None),  # 15
        (12.4338, 2.9503, 1.72916),
        (0.0, 0.7016, 1.84666),
        (18.4298, 1.87, None),
        (0.0, 10.5, 1.54869),
        (0.0, d20, None),  # 20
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
print(json.dumps(out))
