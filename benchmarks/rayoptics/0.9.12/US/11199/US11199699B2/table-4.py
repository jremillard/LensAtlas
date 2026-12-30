"""Miniature camera lens, 4 elements, 1.33 mm, f/1.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.6816, 0.0032513, -0.00045464, 4.2215e-05, -2.4388e-06, 8.5923e-08, -1.6933e-09, 1.4186e-11),
    2: (-1.8432, 0.049848, -0.013412, 0.01011, -0.0050566, 0.0014037, -0.00019848, 1.0821e-05),
    3: (0.0, -0.014665, 0.0099528, -0.0046862, 0.0025192, -0.00087415, 0.00014724, -9.1191e-06),
    4: (0.0, 0.0062869, 0.0276, -0.037309, 0.040859, -0.020944, 0.0044792, -7.9166e-05),
    6: (-8.4774, -0.0090817, 0.0027329, 0.00010834, -0.0008768, 0.00044106, -8.554e-05, 5.5642e-06),
    7: (-0.3875, 0.0028477, -0.0015243, -0.001419, 0.0015157, -0.00064996, 0.00012563, -9.131e-06),
    8: (1.109, 0.007474, -0.0003104, 4.1243e-05, 7.9709e-05, -3.6761e-05, 5.9184e-06, -3.6407e-07),
    9: (0.0, 0.017515, -0.0013089, 0.0012461, -0.00041902, 9.5175e-05, -1.3557e-05, 7.5094e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.6169, 1.0, 1.53),  # 1
    (1.5137, 2.732, None),
    (-9.4857, 0.8017, 1.62),
    (-18.9104, 0.4691, None),
    (0.0, 0.4676, None),  # 5
    (13.3716, 1.5329, 1.53),
    (-2.3495, 0.71, None),
    (8.021, 1.687, 1.62),
    (-5.0401, 1.7092, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.6804, None),  # 11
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
