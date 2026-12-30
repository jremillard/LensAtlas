"""Zoom lens, 6 elements, 6.795 to 19.666 mm, f/3.43 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (14.53, 1.97, 5.8),
    2: (6.17, 2.41, 8.08),
    3: (1.12, 3.21, 11.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.000290406, -2.19067e-05, 1.93834e-06, -3.55926e-08),
    4: (0.0, -0.000625636, -1.55735e-05, 1.40541e-06, -3.74784e-08),
    6: (0.0, -0.000384634, -1.86499e-05, 9.9723e-06, -5.98509e-07),
    9: (0.0, 0.00329823, 0.000217032, -1.07505e-05, 8.77866e-06),
    10: (0.0, 0.000919324, -0.000715668, 0.000238646, -2.14848e-05),
    11: (0.0, 0.00104459, -0.000599256, 0.000245269, -2.50329e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (51.789, 0.7, 1.883),  # 1
        (5.837, 1.71, None),
        (13.554, 1.47, 1.82114),
        (75.183, d4, None),
        (0.0, -0.72, None),  # 5
        (3.826, 3.0, 1.497),
        (-19.669, 0.5, 1.92286),
        (-133.221, 1.09, 1.6935),
        (-23.946, d9, None),
        (-68.471, 0.8, 1.52542),  # 10
        (7.284, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.05, 1.51633),
        (0.0, 0.41, None),  # 15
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
