"""Zoom lens, 5 elements, 6.45928 to 12.8783 mm, f/4 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (19.6841, 3.98109, 1.0, 0.890002),
    2: (10.09022, 3.98109, 2.69982, 0.886134),
    3: (3.59805, 3.98109, 4.99317, 0.878809),
    4: (19.6841, 3.84235, 1.13806, 0.890204),
    5: (10.09022, 3.7587, 2.92151, 0.886591),
    6: (3.59805, 3.61528, 5.35863, 0.879369),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.073232, 5.38199e-05, 1.36522e-07, -3.4815e-11, 1.90786e-12),
    6: (0.308006, -0.000582135, 2.35505e-05, -9.53787e-06, 5.26313e-07),
    7: (-1.707609, 0.00381186, 0.000475326, -4.03714e-05, 1.27667e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (69.80119, 1.0, 1.8042),  # 1
        (8.4934, 2.410246, None),
        (11.56729, 2.054898, 1.84666),
        (16.96132, d4, None),
        (0.0, 0.2, None),  # 5
        (4.38995, 4.971531, 1.691196),
        (-15.84793, 0.400921, None),
        (-7.99712, 1.0, 1.84666),
        (7.06382, d9, None),
        (11.16281, 2.198045, 1.765872),  # 10
        (-65.67787, d11, None),
        (0.0, 2.3, 1.516),
        (0.0, d13, None),  # 13
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:11], first=5))
out["f_e5"] = focal_length(build(table[9:11], first=10))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
