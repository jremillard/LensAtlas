"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.06, 8.825812),
    2: (5.249, 24.817538),
    3: (2.04, 48.303847),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.0, 2.9669e-05, 1.1162e-07, -1.6093e-09, 1.5341e-11, 7.173e-14),
    8: (0.0, 5.8053e-05, 2.405e-08, 1.0665e-08, -1.2709e-10, 8.7161e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (20.888, 1.8, 1.5168),  # 1
        (49.855, 1.2, None),
        (-17.949, 1.0, 1.77551),
        (-37.815, 4.675, None),
        (35.945, 3.5, 1.5168),  # 5
        (-16.745, 2.0, None),
        (0.0, d7, None),
        (-70.68, 4.0, 1.7552),
        (-102.492, 6.0, None),
        (-9.637, 1.044, 1.7495),  # 10
        (-21.15, d11, None),  # 11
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
