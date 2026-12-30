"""Zoom lens, 8 elements, 5.5 to 16.5 mm, f/2.55 to 4.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (14.24, 5.02, 1.0, 1.487221),
    2: (4.39, 4.59, 9.56, 1.482915),
    3: (1.01, 1.34, 18.23, 1.49118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000165845, -3.59273e-07, 1.45015e-08, -1.03399e-10),
    10: (0.0, -0.000451789, -1.37143e-05, 1.65165e-06, -1.7958e-07),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (26.124, 0.8, 1.7433),  # 1
        (8.081, 1.7, None),
        (41.202, 0.8, 1.804),
        (7.977, 2.0, None),
        (11.377, 2.0, 1.846659),  # 5
        (34.56, d6, None),
        (8.026, 2.08, 1.772499),
        (36.765, 1.21, None),
        (0.0, 0.5, None),
        (10.357, 1.83, 1.7433),  # 10
        (-7.057, 0.7, 1.698947),
        (5.746, d12, None),
        (17.773, 1.52, 1.696797),
        (305.433, d14, None),
        (10.446, 2.3, 1.563839),  # 15
        (49.455, 2.0, None),
        (0.0, 2.61, 1.51633),
        (0.0, d18, None),  # 18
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
