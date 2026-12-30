"""Zoom lens, 11 elements, 28.2951 to 85.4017 mm, f/3.3 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15, d21
    1: (1.8837, 3.1101, 1.2558, 6.7027, 7.5972),
    2: (6.3575, 2.5346, 1.8314, 3.0018, 22.5827),
    3: (8.6717, 1.2558, 3.1101, 1.2558, 43.9649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.0, -0.0001413, 4.318e-08, -3.409e-08, 5.802e-10),
}  # fmt: skip


def rows(d4, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (37.7609, 1.256, 1.80518),  # 1
        (19.2931, 1.256, None),
        (15.9288, 5.022, 1.62041),
        (96.4898, d4, None),
        (-126.7035, 1.256, 1.713),  # 5
        (11.6539, 2.888, 1.80518),
        (40.0308, 1.507, None),
        (-22.6318, 1.256, 1.79668),
        (173.2295, d9, None),
        (24.6449, 1.758, 1.58913),  # 10
        (-25.219, d11, None),
        (0.0, 1.884, None),
        (66.7317, 3.516, 1.5186),
        (-7.064, 1.507, 1.80518),
        (-10.3655, d15, None),  # 15
        (-25.1345, 2.637, 1.80518),
        (-13.6624, 0.126, None),
        (-21.2807, 1.256, 1.84042),
        (-77.5442, 4.096, None),
        (-9.4077, 1.507, 1.713),  # 20
        (-48.4592, d21, None),  # 21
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
