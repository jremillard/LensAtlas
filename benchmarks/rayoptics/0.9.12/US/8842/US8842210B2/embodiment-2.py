"""Zoom lens, 8 elements, 11.003 to 35.438 mm, f/1.855 to 5.095. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.55  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16, d21
    1: (26.096, 0.7, 5.21, 5.08, 0.026775),
    2: (10.604, 1.9537, 11.744, 4.632, 0.009885),
    3: (2.75, 2.133, 26.173, 3.931, -0.039934),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.80304e-05, 3.48626e-07, -1.63655e-09, 2.42306e-12),
    2: (0.0, -4.34087e-05, 1.4216e-07, 1.04665e-09, -1.2492e-11),
    6: (0.0, -5.02623e-05, 2.00811e-07, -9.38082e-09, 1.97427e-10),
    7: (0.0, 5.26195e-06, 4.88591e-07, -5.23925e-09, 1.75707e-10),
    13: (0.0, -0.00085728, 1.69717e-05, -1.82e-07, 1.26042e-09),
    14: (0.0, -0.00116374, 2.13885e-05, -4.59796e-07, 3.86935e-09),
    15: (0.0, 2.48695e-06, 5.3888e-07, -6.18114e-09, 7.20872e-16),
    16: (0.0, 4.11603e-05, 8.30781e-08, -3.54062e-09, -5.10862e-12),
}  # fmt: skip


def rows(d4, d12, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-104.6241, 0.5, 1.851348),  # 1
        (15.6174, 4.03, None),
        (23.4091, 2.07, 2.0027),
        (45.0, d4, None),
        (0.0, 0.0, None),  # 5
        (12.1036, 3.15, 1.77376),
        (114.2156, 0.1, None),
        (16.6038, 3.75, 1.83481),
        (-35.7469, 0.86, 1.74901),
        (7.1463, 2.1, None),  # 10
        (16.6769, 2.5, 1.536),
        (-45.5368, d12, None),
        (16.5975, 1.556, 1.536),
        (7.9469, d14, None),
        (38.6079, 3.5, 1.592014),  # 15
        (-25.4583, d16, None),
        (0.0, 0.3, 1.516798),
        (0.0, 0.15, None),
        (0.0, 0.5, 1.556708),
        (0.0, 1.0, None),  # 20
        (0.0, d21, None),  # 21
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
