"""Zoom lens, 9 elements, 4.738 to 21.545 mm, f/3.61 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d8, d9, d14, d16, d18
    1: (0.6, 10.083, 4.076, 3.075, 2.597, 0.8000326),
    2: (7.679, 4.179, 2.608, 6.493, 2.591, 0.7995258),
    3: (15.059, 1.2, 1.0, 10.666, 2.553, 0.8004315),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000178565, -1.7539e-06, 6.61261e-09, 1.23143e-11),
    8: (0.0, -0.000304, -7.18126e-06, 1.05398e-07, -2.21354e-08),
    10: (0.0, -0.000640609, -7.03343e-06, 8.98513e-07, -9.73391e-08),
    11: (0.0, 0.000220124, -8.24086e-06, 1.09927e-06, -1.05069e-07),
    15: (0.0, -5.79936e-05, 8.76394e-06, -2.58155e-07, 4.31238e-09),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (18.565, 0.9, 1.92286),  # 1
        (12.194, 3.9, 1.72342),
        (58.393, d3, None),
        (70.501, 0.84, 1.835),
        (4.859, 2.42, None),  # 5
        (24.219, 2.54, 1.76182),
        (-9.529, 0.74, 1.835),
        (-247.508, d8, None),
        (0.0, d9, None),
        (8.333, 3.01, 1.58913),  # 10
        (-10.376, 0.1, None),
        (12.42, 2.34, 1.755),
        (-7.111, 1.35, 1.68893),
        (4.591, d14, None),
        (13.631, 1.66, 1.58913),  # 15
        (-45.606, d16, None),
        (0.0, 0.9, 1.5168),
        (0.0, d18, None),  # 18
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
