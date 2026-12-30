"""Wide-angle lens, 5 elements, 2.03 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.018509, -0.002345, -0.00045646, -9.9159e-06, 9.708e-06, 2.0726e-06, -3.5303e-07),
    2: (0.0, 0.038669, 0.0090798, 0.0044786, -0.0087981, -2.0173e-15, -6.2024e-17, -1.9349e-18),
    4: (0.0, -0.013291, 0.00048394, -0.006116, 0.0018879, -2.9145e-14, -5.9201e-16, -1.2255e-17),
    5: (0.0, -0.018485, -0.0054299, 0.0010664, -0.00071994, -2.9156e-14, -5.9201e-16, -1.2255e-17),
    6: (0.0, -0.0026105, 0.00016317, 3.6449e-05, -8.4081e-06, -2.9257e-14, -5.9293e-16, -1.2205e-17),
    7: (0.0, -0.0011898, -9.4546e-05, -8.179e-05, -1.1827e-05, -2.8675e-14, -5.9037e-16, -1.2283e-17),
    8: (0.0, 8.1072e-05, -0.00067499, 2.375e-05, 1.5372e-05, -1.2478e-07, -6.0865e-16, -1.2361e-17),
    9: (0.0, 0.0045229, 0.0019497, 0.0001848, 1.0784e-05, -2.9913e-14, -5.7895e-16, -1.2183e-17),
    10: (0.0, -0.012586, -0.0016313, -0.00013523, -4.0942e-05, -2.3649e-08, -5.8617e-16, -1.2377e-17),
    11: (0.0, 0.014921, -0.0052059, -0.00012672, 3.8428e-05, -5.372e-15, -8.1462e-17, -2.051e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.626, 0.5607, 1.53),  # 1
    (1.436, 0.9939, None),
    (0.0, 0.2465, None),
    (18.7795, 1.0585, 1.53),
    (-3.3205, 0.0531, None),  # 5
    (6.0796, 0.7303, 1.53),
    (-17.0918, 1.0523, None),
    (-9.4753, 0.6792, 1.53),
    (-2.635, 0.05, None),
    (2.6414, 1.2568, 1.62),  # 10
    (4.0675, 0.543, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5656, None),  # 13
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
