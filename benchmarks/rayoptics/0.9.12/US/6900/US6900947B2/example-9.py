"""Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (14.749, 2.521, 0.603, 0.7047918),
    2: (4.896, 3.664, 1.372, 0.7068335),
    3: (0.714, 8.419, 0.6, 0.679724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.057547, 0.00073212, 4.0379e-05, -3.0424e-06, 1.5307e-07, -2.7398e-09),
    6: (-3.3793, -0.0026006, -0.00013413, -7.8171e-06, 7.6194e-06, -1.8804e-06),
    12: (-3.904, 0.00067481, 0.00012901, -1.9512e-05, 1.8944e-06, -7.4522e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (21.845, 1.0, 1.77377),  # 1
        (4.532, 2.285, None),
        (7.397, 1.602, 1.84666),
        (11.705, d4, None),
        (0.0, 0.1, None),  # 5
        (8.07, 1.716, 1.58913),
        (-6.828, 0.1, None),
        (33.916, 0.6, 1.84666),
        (10.422, 1.407, 1.8042),
        (-3.231, 1.717, 1.59551),  # 10
        (3.154, d11, None),
        (7.784, 1.2, 1.48749),
        (-32.962, d13, None),
        (0.0, 1.7, 1.5168),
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
