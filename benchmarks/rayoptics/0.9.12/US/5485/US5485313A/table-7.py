"""Zoom lens for an instant camera, 87-177 mm, F/8-14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10, d12
    1: (42.741, 0.018, 128.68),
    2: (20.114, 8.465, 128.682),
    3: (4.937, 19.854, 128.683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.0293e-06, -6.6558e-09, 1.0255e-11, 1.9775e-15, -3.4542e-17, 3.2103e-20),
    3: (0.0, -1.0308e-05, -1.3218e-08, -7.635e-11, 6.5145e-14, 1.4877e-15, -7.007e-18),
    6: (-1.0, -2.3701e-06, -7.6668e-09, -8.1017e-12, 1.8288e-15, -1.0832e-16, -2.4292e-18),
    9: (0.0, -1.6883e-05, 2.2446e-09, 1.0884e-11, 4.2466e-13, 4.4431e-15, 1.2455e-17),
    10: (0.0, -1.1815e-05, 1.3151e-08, -6.4491e-11, 2.7035e-13, 3.0739e-15, 1.7923e-17),
}  # fmt: skip


def rows(d2, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-109.0711, 2.5, 1.51872),  # 1
        (38.6965, d2, None),
        (35.0238, 6.64671, 1.49354),
        (-39.3508, 3.97927, None),
        (-37.6384, 6.65, 1.49354),  # 5
        (-20.1876, 1.09379, None),
        (-21.918, 2.99731, 1.645),
        (-144.6422, 2.5845, None),
        (-121.9281, 4.8711, 1.49354),
        (-21.8807, d10, None),  # 10
        (104.9711, 1.24499, 1.748),
        (31.4413, d12, None),  # 12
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
