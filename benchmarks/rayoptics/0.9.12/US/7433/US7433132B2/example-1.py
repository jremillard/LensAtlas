"""Zoom lens, 8 elements, 6.88 to 46.28 mm, f/3.3 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d15, d17
    1: (0.71, 12.31, 2.3, 5.06),
    2: (7.57, 6.87, 8.77, 3.68),
    3: (13.7, 0.6, 15.01, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.82038e-05, -8.4809e-08, 3.61465e-10, 0.0),
    4: (0.089, 4.60626e-05, 1.28261e-05, -1.58317e-07, 0.0),
    5: (-0.406, -0.000563186, 8.35981e-06, 2.80302e-07, 0.0),
    10: (-0.227, -0.00101015, -2.49056e-05, 0.0, 0.0),
    11: (0.0, 0.00060477, -2.94658e-05, 1.98114e-06, 0.0),
    16: (0.0, 0.000118442, 3.01521e-06, 4.62981e-07, -2e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.698, 0.8, 2.0017),  # 1
        (17.688, 4.06, 1.497),
        (-29.133, d3, None),
        (-12.208, 0.9, 1.8061),
        (5.778, 0.98, None),  # 5
        (9.168, 1.9, 1.92286),
        (26.277, d7, None),
        (0.0, 0.98, None),
        (0.0, -0.1, None),
        (4.6, 3.01, 1.497),  # 10
        (-11.717, 0.2, None),
        (4.992, 1.26, 1.60342),
        (8.287, 0.39, 2.0033),
        (3.23, 0.7, None),
        (0.0, d15, None),  # 15
        (24.719, 1.93, 1.7433),
        (-69.248, d17, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
