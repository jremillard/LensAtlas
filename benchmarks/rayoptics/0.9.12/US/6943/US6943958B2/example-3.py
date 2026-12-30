"""Zoom lens, 12 elements, 11.25 to 21.59 mm, f/2.85 to 3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.56  # no value depends on it

POSITIONS = {  # d12, d23, d26
    1: (30.02014, 30.83039, 8.9e-05),
    2: (12.13323, 39.33862, 0.000209),
    3: (1.5434, 49.00113, 0.000409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.2568, 4.0845e-05, 7.9534e-09, 1.4928e-10, -6.6801e-13),
    19: (-2.9863, 6.2363e-09, 3.8233e-08, 2.5629e-10, -3.2996e-12),
    20: (-1.2082, 2.6128e-05, 2.9162e-08, -2.771e-10, 0.0),
}  # fmt: skip


def rows(d12, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (39.4656, 2.7, 1.7725),  # 1
        (19.1575, 3.8376, None),
        (23.4988, 2.9, 1.8061),
        (12.3518, 8.7545, None),
        (-321.5338, 1.75, 1.8044),  # 5
        (38.1909, 5.6587, None),
        (51.8517, 4.25, 1.74077),
        (-62.4189, 3.67042, None),
        (-49.81, 1.7, 1.883),
        (-634.3371, 0.1, None),  # 10
        (76.0148, 2.8, 1.78472),
        (279.3232, d12, None),
        (0.0, 1.0, None),
        (26.6837, 3.5381, 1.53172),
        (-58.7525, 6.6753, None),  # 15
        (-105.7861, 3.2705, 1.48749),
        (-16.5092, 1.66, 1.83481),
        (483.0727, 0.5116, None),
        (31.5949, 9.634, 1.58913),
        (-24.9249, 0.3176, None),  # 20
        (-43.5703, 1.37, 1.8044),
        (23.2096, 7.6628, 1.48749),
        (-18.817, d23, None),
        (0.0, 4.65, 1.51633),
        (0.0, 1.0, None),  # 25
        (0.0, d26, None),  # 26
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
