"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.6 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20
    1: (0.16, 3.42, 1.25, 0.5972717),
    2: (2.16, 1.42, 0.49, 1.360913),
    3: (3.34, 0.25, 1.25, 0.5857034),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.3198, -0.033984, -0.0037102, -0.0038384, -0.00077012),
    18: (0.26967, -0.0058794, -0.0016763, -0.012876, 0.00087071),
}  # fmt: skip


def rows(d5, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (7.0009, 0.177, 1.80518),  # 1
        (3.8488, 0.8142, 1.60311),
        (197.4586, 0.0354, None),
        (3.4593, 0.4956, 1.6935),
        (8.4416, d5, None),  # 5
        (6.2214, 0.0885, 1.883),
        (0.9967, 0.462, None),
        (-2.2273, 0.0885, 1.6968),
        (6.1217, 0.1947, None),
        (2.9634, 0.3009, 1.84666),  # 10
        (57.0023, d11, None),
        (0.0, 0.1947, None),
        (2.6139, 0.5841, 1.58313),
        (-6.5823, d14, None),
        (3.0013, 0.0885, 1.84666),  # 15
        (1.3629, 0.0757, None),
        (1.5854, 0.7257, 1.58313),
        (-3.3155, 1.1504, None),
        (0.0, 0.9381, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
