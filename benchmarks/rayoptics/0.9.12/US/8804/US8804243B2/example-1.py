"""Zoom lens, 15 elements, 1 to 12.44 mm, f/1.85 to 3.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d19, d21, d29
    1: (0.224, 5.518, 1.726, 0.695, 0.252105),
    2: (3.369, 2.372, 0.798, 1.623, 0.252435),
    3: (5.294, 0.447, 1.011, 1.41, 0.256622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.000484185, -7.30657e-06, -1.8996e-07, 2.46552e-08),
    9: (0.0, -0.0192177, 0.028684, -0.0090783, 0.0),
    10: (0.0, -0.0304466, 0.0269806, 0.0180995, -0.0126046),
    15: (0.0, -0.00498834, 0.00112802, 0.0, 0.0),
    16: (0.0, -0.00282963, 0.00220819, -0.000253557, 1.48778e-05),
    20: (0.0, -0.0115713, 0.00872308, 0.0, 0.0),
    21: (0.0, 0.0101814, 0.00278019, 0.00439223, -0.00143377),
    22: (0.0, -0.0485768, 0.0552253, 0.0, 0.0),
    23: (0.0, -0.10146, 0.0762273, -0.0234659, 0.0144526),
    24: (0.0, -0.0242722, 0.00472927, -0.00179768, 3.04912e-06),
    25: (0.0, 0.0595776, -0.00333092, 1.54207e-05, 0.000108795),
    27: (0.0, 0.0598079, -0.0058583, 0.0057044, -0.0051228),
}  # fmt: skip


def rows(d8, d13, d19, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (-19.1606, 0.287, 2.001),  # 1
        (80.3153, 0.214, None),
        (-58.9991, 1.277, 1.59282),
        (-4.7996, 0.303, 1.90366),
        (-33.1179, 0.8, 1.72916),  # 5
        (-7.2805, 0.048, None),
        (7.1434, 0.872, 1.85135),
        (-32.0626, d8, None),
        (-38.3212, 0.208, 1.88202),
        (2.0542, 0.464, None),  # 10
        (-2.4133, 0.144, 1.883),
        (3.0122, 0.486, 1.94595),
        (-7.9896, d13, None),
        (0.0, 0.495, None),
        (3.6892, 0.767, 1.88202),  # 15
        (-7.9507, 0.224, None),
        (4.1823, 0.744, 1.48749),
        (-4.0352, 0.144, 2.0006),
        (3.3975, d19, None),
        (2.662, 0.677, 1.55332),  # 20
        (-3.9843, d21, None),
        (-3.4775, 0.224, 1.88202),
        (2.3331, 0.447, None),
        (2.0237, 1.455, 1.5346),
        (-2.0641, 0.316, None),  # 25
        (-7.6599, 0.479, 1.5346),
        (-2.8741, 0.435, None),
        (0.0, 0.54, 1.5168),
        (0.0, d29, None),  # 29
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
