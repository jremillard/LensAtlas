"""Zoom lens, 16 elements, 1.000 to 19.042 mm, f/1.65 to 3.60. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d15, d22, d27, d33
    1: (0.2133, 12.8918, 3.6402, 0.4803, 0.00624425),
    2: (8.5862, 4.5189, 2.2958, 1.8247, 0.00980027),
    3: (12.6312, 0.4739, 2.0626, 2.0578, 0.00832063),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00455156, -0.000351639, 2.072e-05, -1.41884e-06),
    17: (0.0, -0.000599626, -3.15997e-05, -5.1213e-06, -3.0062e-07),
    23: (0.0, -0.00046794, -0.000302658, 6.54116e-05, -2.04795e-06),
    24: (0.0, 0.00411688, -0.00061984, 0.000162231, -1.20261e-05),
}  # fmt: skip


def rows(d7, d15, d22, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (187.2038, 0.4028, 1.90366),  # 1
        (14.5735, 2.596, 1.497),
        (-44.7867, 0.0355, None),
        (14.7986, 1.5404, 1.72916),
        (95.9716, 0.0355, None),  # 5
        (16.327, 0.8559, 1.83481),
        (31.2796, d7, None),
        (17.6748, 0.0474, 1.5361),
        (11.7523, 0.1896, 1.883),
        (2.1934, 1.5313, None),  # 10
        (-3.3743, 0.1422, 1.883),
        (-14.218, 0.0355, None),
        (26.5108, 0.1422, 1.90366),
        (9.6641, 0.6703, 1.94595),
        (-9.6641, d15, None),  # 15
        (0.0, 1.1848, None),
        (3.4609, 0.7833, 1.68893),
        (44.0876, 0.1422, 1.8061),
        (3.618, 0.5368, None),
        (8.036, 0.1422, 1.8061),  # 20
        (4.9364, 0.7131, 1.48749),
        (-15.9885, d22, None),
        (3.385, 1.5006, 1.6935),
        (-8.8783, 0.0355, None),
        (-20.026, 0.1422, 1.834),  # 25
        (2.4171, 1.1653, 1.497),
        (-7.742, d27, None),
        (0.0, 0.1019, 1.5168),
        (0.0, 0.4645, 1.618),
        (0.0, 0.2915, None),  # 30
        (0.0, 0.4028, 1.5168),
        (0.0, 3.673, 1.5168),
        (0.0, d33, None),  # 33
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
