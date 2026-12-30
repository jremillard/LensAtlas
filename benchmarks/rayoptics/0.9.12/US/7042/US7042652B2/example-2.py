"""Zoom lens, 8 elements, 6.3 to 17.96 mm, f/2.82 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (16.795, 5.246, 1.145158),
    2: (7.486, 10.952, 1.145066),
    3: (1.969, 20.59, 1.144477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00022141403, -9.8315512e-07, -1.2665146e-07, 2.1892832e-09),
    2: (0.0, -0.00041319057, 3.5767279e-06, -1.0285107e-06, 0.0),
    6: (0.0, -0.00048507047, -3.6847986e-06, -3.8677473e-07, 5.3001741e-09),
    12: (0.0, -0.0012302973, -3.4096106e-05, -2.3506071e-06, 0.0),
    13: (0.0, -0.0009039241, -2.9013757e-05, -8.8562562e-07, 0.0),
    14: (0.0, -0.00020228644, 2.1015759e-06, -4.8545406e-08, 0.0),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-31.648, 1.8, 1.53048),  # 1
        (5.645, 3.2, None),
        (10.861, 2.4, 1.62017),
        (25.37, d4, None),
        (0.0, 0.4, None),  # 5
        (7.9, 3.056, 1.53048),
        (-19.046, 1.0, None),
        (127.253, 1.808, 1.835),
        (-5.668, 0.01, 1.514),
        (-5.668, 1.5, 1.6727),  # 10
        (6.5, 1.5, None),
        (12.359, 1.8, 1.53048),
        (44.765, d13, None),
        (19.099, 2.381, 1.53048),
        (-22.808, 1.96, None),  # 15
        (0.0, 0.5, 1.54426),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.5168),
        (0.0, d19, None),  # 19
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
