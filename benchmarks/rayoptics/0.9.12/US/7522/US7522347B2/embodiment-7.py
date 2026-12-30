"""Zoom lens, 8 elements, 6.32 to 18.202 mm, f/2.6 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d10, d12, d18
    1: (12.667, 2.624, 2.542, 0.367723),
    2: (6.493, 6.366, 2.437, 0.370544),
    3: (2.33, 12.953, 2.55, 0.369579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.8073, -0.00043618, 3.8856e-05, -1.3045e-06, 1.5738e-08),
    2: (-68.5453, 0.0012061, -2.3931e-05, 2.6541e-07, 0.0),
    3: (-77.8212, 0.00020577, 3.6533e-05, -1.6516e-06, 2.1313e-08),
    4: (-2.5494, 0.001862, -9.3264e-05, -3.0629e-06, 0.0),
    5: (-4.6926, 0.00082896, -0.00016537, 5.9244e-06, 0.0),
    12: (-1.6436, -0.00045607, 1.395e-06, 2.7378e-07, -5.72e-09),
    13: (-0.9892, -0.0021476, 6.9184e-05, -1.2423e-07, 0.0),
}  # fmt: skip


def rows(d3, d10, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-13.763, 0.9, 1.58313),  # 1
        (12.899, 0.411, 1.63494),
        (26.212, d3, None),
        (4.842, 1.769, 1.80139),
        (-17.622, 0.1, None),  # 5
        (0.0, 0.2, None),
        (13.79, 1.13, 1.801),
        (-11.621, 0.007, 1.56384),
        (-11.621, 0.5, 1.80518),
        (3.138, d10, None),  # 10
        (-37.451, 2.39, 1.52542),
        (-5.671, d12, None),
        (-11.611, 1.0, 1.52542),
        (-10.0, 0.13, None),
        (0.0, 0.4, 1.54771),  # 15
        (0.0, 0.2, None),
        (0.0, 0.5, 1.51633),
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
