"""Zoom lens, 13 elements, 1 to 22.53 mm, f/2.87 to 4.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d13, d18, d20, d23, d25
    1: (0.14, 8.417, 0.299, 0.287, 2.191, 1.395, 0.222396),
    2: (5.241, 2.614, 0.028, 2.218, 1.033, 2.553, 0.221113),
    3: (7.6, 0.386, 0.9, 2.99, 0.832, 2.754, 0.217301),
    4: (8.731, 0.373, 0.514, 3.376, 2.314, 1.272, 0.205785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (2.0, -0.0183439, -0.00287054, -0.000113602, -0.000221056),
    21: (-4.5634, 0.0177025, -0.000535615, -0.00283188, 0.00118958),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (15.145, 0.261, 1.90366),  # 1
        (8.22, 0.851, 1.497),
        (-65.476, 0.037, None),
        (7.563, 0.627, 1.603),
        (31.906, d5, None),  # 5
        (9.199, 0.136, 1.883),
        (1.685, 0.966, None),
        (-5.34, 0.112, 1.755),
        (6.732, 0.054, None),
        (3.565, 0.494, 1.92286),  # 10
        (-230.842, 0.112, 1.7725),
        (12.373, d12, None),
        (0.0, d13, None),
        (3.048, 0.746, 1.618),
        (-6.125, 0.493, None),  # 15
        (2.921, 0.424, 1.618),
        (-2.051, 0.112, 1.59551),
        (1.735, d18, None),
        (-836.036, 0.112, 1.6968),
        (6.196, d20, None),  # 20
        (2.786, 0.616, 1.58913),
        (-3.951, 0.103, 1.92286),
        (-5.749, d23, None),
        (0.0, 0.267, 1.5168),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
