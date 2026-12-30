"""Zoom lens, 6 elements, 39.301 to 111.012 mm, f/4.76 to 10.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (12.99, 9.12),
    2: (5.28, 36.5),
    3: (1.64, 72.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (8.736, 7.0798e-05, 3.47056e-07, 7.62762e-09, -1.38761e-10, 2.17801e-12),
    8: (-12.046, -4.38457e-05, -2.55084e-07, -5.8943e-09, 6.57033e-11, -8.03235e-13),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (461.1, 1.45, 1.6935),  # 1
        (55.393, 3.97, None),
        (58.251, 1.7, 1.6727),
        (18.388, 8.44, 1.56384),
        (-14.685, 1.0, None),  # 5
        (0.0, d6, None),
        (-98.256, 1.6, 1.58313),
        (43.393, 1.25, None),
        (34.229, 3.71, 1.54814),
        (-43.523, 4.39, None),  # 10
        (-10.66, 1.55, 1.713),
        (-46.608, d12, None),  # 12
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
