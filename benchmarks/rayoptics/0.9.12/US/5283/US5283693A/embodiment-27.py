"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.965, 8.55, 35.229625),
    2: (8.433, 17.887, 35.231434),
    3: (1.5, 30.715, 35.234339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.1315e-05, -2.0835e-07, 2.0182e-09, -9.1446e-12, 2.2452e-14),
    3: (0.0, -9.4258e-05, 5.095e-08, -3.4422e-09, -1.2714e-11, 1.2617e-14),
    4: (0.0, -8.1985e-05, 1.9722e-07, -7.6604e-09, 5.7145e-11, -2.2418e-13),
    6: (0.0, -8.4015e-06, -5.3066e-08, 6.6358e-10, -7.9093e-12, 3.8347e-14),
    8: (0.0, 6.7423e-05, 1.6107e-07, -6.2744e-09, 4.6187e-13, -8.2214e-14),
    9: (0.0, 0.00014236, 3.6046e-07, 2.1154e-09, -1.7834e-11, -4.1541e-13),
    10: (0.0, -3.2308e-06, 8.1768e-08, -7.1421e-10, 2.75e-12, -1.3482e-15),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-170.416, 1.512, 1.765),  # 1
        (21.21, 4.516, None),
        (37.799, 3.709, 1.7552),
        (102.293, d4, None),
        (0.0, 3.0, None),  # 5
        (14.331, 6.173, 1.5817),
        (-150.628, 4.545, None),
        (-60.123, 2.428, 1.84666),
        (537.386, d9, None),
        (26.725, 2.0, 1.7552),  # 10
        (22.657, d11, None),  # 11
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
