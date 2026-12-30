"""Zoom lens, 11 elements, 16.146 to 53.85 mm, f/3.62 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (0.44, 2.87666, 19.29016, 6.18178, 18.11816, 9.764077),
    2: (8.87257, 3.12901, 8.43762, 3.32394, 30.39738, 9.763766),
    3: (22.67111, 4.33617, 2.59994, 1.65001, 42.55296, 9.763296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.18151e-06, -2.01833e-07, 2.53333e-09, -1.29107e-11),
    7: (0.0, -3.23283e-05, -1.88341e-07, 1.96755e-09, -1.43273e-11),
    13: (0.0, -3.22004e-05, -9.60992e-07, 1.55589e-08, -2.82657e-10),
    14: (0.0, 3.53815e-06, -8.66214e-07, 1.17377e-08, -2.24402e-10),
    18: (-1.27337, -1.58768e-05, -1.86624e-07, 6.94712e-10, -5.97184e-12),
    19: (0.0, 3.3164e-05, -1.06067e-07, -6.29723e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (44.83622, 1.3, 1.84666),  # 1
        (30.32788, 5.8025, 1.7725),
        (152.20233, d3, None),
        (55.56877, 0.97009, 2.001),
        (10.8511, 6.67902, None),  # 5
        (-40.92454, 0.8, 1.7703),
        (36.32245, 0.65885, None),
        (30.89732, 4.44422, 1.84666),
        (-26.99833, d9, None),
        (-24.45877, 0.8, 1.6485),  # 10
        (-103.58339, d11, None),
        (0.0, 1.45008, None),
        (16.52481, 5.35383, 1.51633),
        (-25.99633, 0.1, None),
        (23.78029, 3.61747, 1.51742),  # 15
        (-22.01894, 1.45, 1.834),
        (17.55937, d17, None),
        (19.8852, 5.3, 1.58913),
        (-22.74438, 0.1, None),
        (53.58387, 0.8, 1.90366),  # 20
        (18.67841, d21, None),
        (0.0, 0.7, 1.5377),
        (0.0, 1.5, None),
        (0.0, 0.7, 1.5),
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
