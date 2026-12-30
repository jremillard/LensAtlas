"""Miniature camera lens, 6 elements, 3.22 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-19.6538, -0.0598784, -0.0932817, 0.158021, -0.322428, 0.185673, -0.0253304),
    2: (-8.66069, -0.0928055, -0.107523, 0.18073, -0.14098, -0.0808661, 0.00999106),
    4: (-15.9045, 0.0746468, -0.308145, 0.403065, -0.676638, 0.827203, -0.388299),
    5: (-4.27272, -0.0531186, -0.0579004, -0.114861, 0.0583273, 0.000215383, 0.0),
    6: (-3.45802, 0.00853517, 0.000457852, -0.105887, 0.0295051, -1.79356e-05, 0.0),
    7: (-20.0, -0.0830613, -0.0689247, 0.0837811, -0.270006, 0.355949, -0.146743),
    8: (-1.0, -0.21733, -0.18654, 0.402798, -0.364133, 0.159262, -0.0200935),
    9: (-1.0, -0.212483, -0.0330401, 0.13463, -0.0745889, 0.0371421, -0.00935108),
    10: (10.1914, 0.117011, 0.0383202, -0.215807, 0.301869, -0.173534, 0.0388854),
    11: (-5.22277, -0.0679714, 0.185136, -0.123768, 0.0650748, -0.0176647, 0.000665599),
    12: (-1.0, -0.177612, -0.00819493, 0.0396939, -0.00948961, -0.00221593, 0.00100118),
    13: (-4.93679, -0.112027, 0.0376893, -0.0124325, 0.00284574, -0.00042638, 2.33846e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-62.5, 0.477, 1.544),  # 1
    (-1.73368, -0.071, None),
    (0.0, 0.245, None),
    (2.40962, 0.343, 1.65),
    (1.28843, 0.228, None),  # 5
    (8.6654, 0.493, 1.544),
    (-8.0984, 0.15, None),
    (4.6207, 0.289, 1.614),
    (2.97501, 0.196, None),
    (-4.1217, 0.461, 1.544),  # 10
    (-1.2183, 0.137, None),
    (3.3133, 0.706, 1.514),
    (1.07016, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.341144, None),  # 15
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
