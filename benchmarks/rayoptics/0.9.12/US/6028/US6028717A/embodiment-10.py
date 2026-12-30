"""Zoom lens, 6 elements, 3.3 to 33 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.16  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14
    1: (1.174, 6.933, 2.5, 1.870005),
    2: (8.011, 2.503, 6.93, 1.865203),
    3: (17.101, 0.501, 8.932, 1.860931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 0.0070975, -0.0033106, 0.00090948, -9.1009e-05, 1.5581e-06),
    5: (0.0, -0.0050268, -0.0022635, -0.002049, 0.0012188, -0.00020492),
    9: (0.0, -0.0067922, 0.004376, -0.0047283, 0.0017022, -0.00028605),
    11: (0.0, 0.0089966, 0.00096879, 0.0002815, -0.00060519, 0.00027835),
    12: (0.0, 0.023388, 0.012923, -0.0090422, 0.0048878, -0.00039886),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (14.544, 0.6, 1.80741),  # 1
        (8.856, 3.2, 1.63854),
        (255.17, d3, None),
        (-11.63, 0.5, 1.7725),
        (2.135, 1.327, None),  # 5
        (5.037, 1.2, 1.7985),
        (13.642, d7, None),
        (0.0, 0.4, None),
        (2.063, 1.761, 1.48749),
        (-4.393, 0.2, None),  # 10
        (-4.18, 0.655, 1.80741),
        (89.289, d12, None),
        (0.0, 4.0, 1.5168),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
