"""Zoom lens, 13 elements, 3.61 to 147.01 mm, f/2.39 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22, d25
    1: (0.5, 27.58, 14.47, 1.8, 3.52, 7.71),
    2: (18.9, 10.37, 1.37, 5.23, 4.97, 15.1),
    3: (73.36, 1.0, 1.55, 18.0, 17.14, 8.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (45.6708, 1.51738e-05, -2.00294e-08, 1.72932e-11, 0.0),
    7: (-0.0189235, 1.71666e-07, -6.08488e-07, 2.01545e-09, 0.0),
    13: (-0.266277, -6.3612e-05, -4.97651e-07, -1.24558e-08, 2.62605e-10),
    14: (-36.3265, 3.23736e-05, -6.83837e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (125.306, 1.2, 1.8061),  # 1
        (56.209, 6.3, 1.59282),
        (-427.337, 0.18, None),
        (47.706, 3.1, 1.497),
        (120.064, d5, None),  # 5
        (135.563, 0.7, 1.883),
        (8.226, 6.12, None),
        (-34.247, 0.7, 1.7725),
        (27.949, 0.2, None),
        (18.064, 1.85, 1.92286),  # 10
        (117.275, d11, None),
        (0.0, d12, None),
        (9.83, 4.35, 1.55332),
        (-70.795, 0.84, None),
        (43.219, 0.6, 1.64769),  # 15
        (10.161, 0.35, None),
        (13.563, 0.7, 1.804),
        (8.515, 2.6, 1.48749),
        (-24.771, 0.3, None),
        (0.0, d20, None),  # 20
        (47.53, 0.7, 1.48749),
        (16.022, d22, None),
        (18.573, 2.85, 1.7859),
        (-29.299, 0.6, 1.94595),
        (-278.431, d25, None),  # 25
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 27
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
