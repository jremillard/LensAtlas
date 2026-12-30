"""Zoom lens, 7 elements, 5.97 to 23.8 mm, f/2.87 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (20.83, 8.73, 1.53, 0.905732),
    2: (5.18, 17.51, 1.48, 0.916744),
    3: (1.23, 26.29, 1.43, 0.948867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.1365, 0.000990788, -1.06669e-05, 1.25998e-07, -5.67618e-10),
    6: (-0.423174, 0.000228241, 6.49652e-06, 5.91858e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (74.124, 1.2, 1.85135),  # 1
        (5.717, 1.8, None),
        (9.882, 2.15, 1.84666),
        (29.414, d4, None),
        (0.0, -0.5, None),  # 5
        (4.513, 1.94, 1.80447),
        (7.214, 0.5, 1.805181),
        (3.854, 0.83, None),
        (9.715, 0.5, 2.00069),
        (5.594, 1.8, 1.772499),  # 10
        (-36.753, d11, None),
        (11.371, 1.5, 1.48749),
        (50.01, d13, None),
        (0.0, 1.4, 1.51633),
        (0.0, d15, None),  # 15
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
