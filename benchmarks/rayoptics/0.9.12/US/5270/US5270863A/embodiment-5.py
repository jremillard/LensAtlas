"""Zoom lens, 6 elements, 10 to 20 mm, f/4.8 to 9.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d12, d14
    1: (8.919, 1.44, 8.162, 1.15987),
    2: (4.819, 3.349, 10.353, 1.159938),
    3: (1.0, 1.522, 16.029, 1.159778),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00026933, -4.1289e-06, 4.8726e-07),
}  # fmt: skip


def rows(d5, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (58.2042, 1.0, 1.7725),  # 1
        (6.6201, 3.1178, None),
        (7.7987, 1.9, 1.64769),
        (10.9759, 1.7347, None),
        (0.0, d5, None),  # 5
        (21.9653, 2.6, 1.717),
        (-17.6967, 0.2, None),
        (8.1321, 4.5186, 1.56732),
        (-10.0748, 2.3355, 1.80518),
        (7.3687, d10, None),  # 10
        (37.4844, 1.9, 1.60342),
        (-29.8221, d12, None),
        (0.0, 0.6, 1.51633),
        (0.0, d14, None),  # 14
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
