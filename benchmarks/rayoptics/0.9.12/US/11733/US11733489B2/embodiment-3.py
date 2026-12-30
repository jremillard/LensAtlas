"""Infrared lens with one glass and four plastic lenses, 5 elements, 4.3 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47733, -0.0014453, -0.0025932, -0.00014082, 6.4989e-05, 7.928e-06, -4.3786e-06, 3.3485e-07),
    2: (-0.44302, 0.014125, 0.0086994, -0.009438, 0.002929, 0.0017388, -0.0013928, 0.00029323),
    4: (10.497, 0.0094637, -0.014951, 0.015707, -0.010482, 0.0037524, -0.00068295, 4.8273e-05),
    5: (-0.57719, 0.042927, -0.024226, 0.0094502, -0.0026687, 0.00034672, 1.1906e-05, -5.5666e-06),
    6: (15.179, -0.018467, -0.0021777, 0.0026153, -0.0017587, 0.00053034, -8.1041e-05, 5.4968e-06),
    7: (-4.44, -0.035807, 0.016064, -0.0055898, 0.00062929, 0.0001975, -7.0713e-05, 6.6981e-06),
    10: (-502.71, -0.026327, -0.0010701, -0.00050863, 0.00011279, 1.5002e-05, 2.4131e-06, -6.3361e-07),
    11: (241.51, -0.0089119, -0.0013679, 0.00059375, -4.791e-05, 1.6501e-05, -3.7389e-06, 3.0013e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.207, 0.455, 1.5281),  # 1
    (1.374, 1.554, None),
    (0.0, 0.036, None),
    (7.467, 1.683, 1.5281),
    (-2.072, 0.029, None),  # 5
    (8.748, 1.081, 1.6234),
    (2.01, 0.273, None),
    (8.786, 1.615, 1.7193),
    (-4.518, 0.11, None),
    (-114.808, 0.781, 1.6234),  # 10
    (43.978, 1.251, None),
    (0.0, 0.7, 1.51),
    (0.0, 2.35, None),  # 13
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
