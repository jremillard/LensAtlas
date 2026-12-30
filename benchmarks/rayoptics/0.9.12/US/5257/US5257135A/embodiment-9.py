"""Zoom lens, 8 elements, 36 to 78 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d10, d16
    1: (3.0, 5.59, 7.0, 44.72198),
    2: (9.764, 4.151, 4.0, 52.65773),
    3: (25.784, 3.0, 1.0, 60.30504),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 6.144e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 7.8125e-06, 8.7052e-08, -5.2325e-11, -6.8731e-13, 7.3651e-16),
    9: (0.0, -1.2638e-05, -5.5086e-08, -4.242e-11, -8.2369e-13, -1.8985e-14),
    11: (0.0, -2.1071e-05, -1.2531e-07, -1.1741e-09, -2.6426e-12, -2.3986e-14),
    12: (0.0, 3.3198e-05, 5.732e-08, -1.4246e-09, 2.1759e-12, 1.8895e-14),
    13: (0.0, 1.6847e-06, 4.7239e-08, 1.4594e-10, -7.0998e-13, -8.4718e-15),
    14: (0.0, 1.1271e-06, -2.8136e-08, -2.3782e-10, -5.0993e-14, 2.2578e-15),
    15: (0.0, -4.4157e-05, -1.8505e-07, -4.756e-09, 5.6939e-13, 1.837e-15),
}  # fmt: skip


def rows(d5, d9, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (96.615, 1.7, 1.84666),  # 1
        (51.0, 7.0, 1.671),
        (-967.305, 0.1, None),
        (29.237, 4.0, 1.7725),
        (30.653, d5, None),  # 5
        (-124.534, 2.5, 1.7725),
        (11.234, 3.919, None),
        (19.45, 3.0, 1.78472),
        (37.962, d9, None),
        (0.0, d10, None),  # 10
        (14.768, 3.5, 1.5168),
        (-56.111, 1.0, None),
        (-49.257, 3.5, 1.5168),
        (-19.546, 1.0, None),
        (40.339, 2.868, 1.84666),  # 15
        (18.679, d16, None),  # 16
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
