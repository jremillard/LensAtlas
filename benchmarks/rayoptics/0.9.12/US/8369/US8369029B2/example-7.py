"""Miniature camera lens, 5 elements, 4.42 mm, f/2.80. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3
    1: (0.135,),
    2: (0.22,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.53308, 0.206148, -0.191213, 0.263242, -0.255248, 0.183468, -0.0731289),
    3: (-1.0, 0.0274212, 0.0694816, -0.274827, 0.358838, 0.0735091, -0.261129),
    4: (0.0, 0.0130122, -0.095212, 0.321976, -0.867584, 1.3064, -0.733729),
    5: (6.32965, -0.0322501, -0.062847, 0.128601, -0.29761, 0.400192, -0.202522),
    6: (0.0, -0.11497, -0.190411, 0.38894, -0.436917, 0.192452, 0.0),
    7: (0.0, -0.0791341, -0.118855, 0.127893, -0.0573662, 0.0194791, 0.0),
    8: (3.56937, 0.0587036, 0.0343164, -0.214235, 0.310955, -0.168896, 0.0335709),
    9: (-4.27834, -0.101422, 0.130526, -0.114388, 0.06731, -0.0175267, 0.00140333),
    10: (-21.9038, -0.00983303, -0.0294863, 0.0121306, -0.000796586, -0.00020746, 2.49026e-05),
    11: (-9.19797, -0.0471523, 0.0126155, -0.00581578, 0.00154951, -0.000208263, 1.12703e-05),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, -0.189, None),  # 1
        (1.689732, 0.574, 1.544),
        (-47.619048, d3, None),
        (21.556835, 0.28, 1.65),
        (3.187194, 0.601, None),  # 5
        (-17.583238, 0.314, 1.65),
        (-28.169014, 0.171, None),
        (-2.894555, 0.686, 1.544),
        (-1.260456, 0.501, None),
        (-7.304873, 0.715, 1.544),  # 10
        (2.280392, 0.7, None),
        (0.0, 0.3, 1.516),
        (0.0, 0.254, None),  # 13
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
print(json.dumps(out))
