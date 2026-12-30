"""Small zoom lens for an electronic camera, 4-8 mm, F/1.8-2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (6.974, 0.311, 1.76484),
    2: (2.269, 5.016, 1.76473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00010654, -1.6347e-06, 4.8346e-08, -4.1311e-10, -6.4586e-13, 2.5285e-14),
    3: (0.0, -0.001651, 0.00022595, -8.7853e-05, 3.8498e-06, 9.6269e-07, -7.2923e-08),
    4: (0.0, -0.0011892, -0.00019645, 0.00011723, -9.3873e-06, -2.5734e-06, 2.9434e-07),
    6: (0.0, -0.0038633, -0.00045747, 2.0174e-05, -3.203e-06, -1.0994e-06, -9.8583e-08),
    7: (0.0, -0.0014714, -0.00016908, -7.8496e-05, -6.8306e-06, -2.5379e-07, 1.0984e-07),
    8: (0.0, -0.0014714, 0.00016908, 7.8496e-05, 6.8306e-06, 2.5379e-07, -1.0984e-07),
    9: (0.0, 0.0038633, 0.00045747, -2.0174e-05, 3.203e-06, 1.0994e-06, 9.8583e-08),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (15.7205, 7.27585, 1.59495),  # 1
        (3.2659, d2, None),
        (6.2738, 4.20811, 1.49354),
        (-5.3778, 1.73, None),
        (0.0, d5, None),  # 5
        (3.608, 1.44262, 1.49354),
        (5.4227, 1.16042, None),
        (-5.4227, 1.44262, 1.49354),
        (-3.608, d9, None),  # 9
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
print(json.dumps(out))
