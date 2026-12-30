"""Wide projection television lens, 71.7-72.1 mm, F/1.07, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (780.554, 27.464, 0.0),
    2: (927.797, 26.695, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.8922e-06, -1.0647e-09, 2.4696e-13, 1.4106e-16, 1.9463e-20, -2.0344e-23),
    2: (0.0, -1.0816e-06, 1.9321e-09, -4.9693e-13, 3.882e-16, -4.856e-19, 1.631e-22),
    3: (0.0, 2.2295e-06, 5.0884e-10, -6.0202e-14, -4.5888e-16, -2.9544e-19, 1.8794e-22),
    4: (0.0, 5.6595e-07, -1.8272e-09, 1.6732e-13, 1.5329e-17, -3.956e-21, 1.7123e-23),
    7: (0.0, -1.5032e-06, 9.085e-10, -2.6234e-12, 3.0813e-16, 2.7131e-19, 3.3196e-22),
    8: (0.0, -1.3761e-06, -6.4372e-10, -9.191e-13, -1.0402e-15, 7.8305e-19, 5.3585e-22),
    9: (0.0, 2.3662e-07, 1.1168e-09, 4.8664e-12, -5.521e-15, 2.7719e-18, -5.4088e-22),
    10: (0.0, 2.2145e-06, 1.9525e-09, -2.2516e-12, 1.1537e-14, -1.0936e-17, 3.1154e-21),
    11: (0.0, -5.4861e-06, 8.9889e-09, -2.0404e-11, 2.4235e-14, -1.4368e-17, 3.0415e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (71.3465, 9.0, 1.49354),  # 1
        (474.9761, 4.93123, None),
        (-269.6862, 6.0, 1.49354),
        (103.2843, 1.0, None),
        (110.1982, 20.0, 1.64128),  # 5
        (-110.1982, 0.5, None),
        (57.8185, 10.0, 1.49354),
        (77.125, 7.2511, None),
        (-637.2479, 10.6, 1.49354),
        (-87.0581, d10, None),  # 10
        (-48.8683, 4.0, 1.49354),
        (-44.0, 7.0, 1.423),
        (0.0, 14.1, 1.566),
        (-350.0, d14, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
