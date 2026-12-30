"""Zoom lens, 9 elements, 4.59 to 13.38 mm, f/3.48 to 4.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16
    1: (0.351, 4.811, 4.728, 1.374),
    2: (2.877, 2.285, 2.799, 3.303),
    3: (4.812, 0.35, 0.588, 5.514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000174626, 1.12437e-05, -1.6313e-06, 1.42745e-07),
    6: (0.0, 4.4571e-05, 1.28589e-05, -1.46871e-06, 1.40208e-07),
    12: (0.0, -0.000940814, -0.000258808, 7.86859e-05, -8.24435e-06),
    13: (0.0, 0.000406094, -0.00025795, 7.86552e-05, -8.19287e-06),
    15: (0.0, -3.10108e-06, 8.21332e-05, -2.41434e-05, 3.50987e-06),
    16: (0.0, 0.000653024, 0.000136385, -4.32446e-05, 5.8126e-06),
    17: (0.0, 0.000389439, 0.00031668, -0.000109023, 1.69552e-05),
    18: (0.0, 0.00141938, 0.000448397, -0.000151077, 2.27742e-05),
}  # fmt: skip


def rows(d6, d11, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (23.363, 0.52, 1.94595),  # 1
        (6.8, 1.241, None),
        (0.0, 5.9, 1.883),
        (0.0, 0.2, None),
        (8.534, 1.489, 1.75501),  # 5
        (-18.719, d6, None),
        (103.282, 0.38, 1.83481),
        (5.289, 0.628, None),
        (-11.41, 0.33, 1.83481),
        (6.87, 0.769, 1.94595),  # 10
        (39.797, d11, None),
        (5.838, 1.112, 1.4971),
        (-17.386, 0.67, None),
        (0.0, d14, None),
        (8.999, 0.98, 1.4971),  # 15
        (-13.071, d16, None),
        (10.906, 1.19, 1.4971),
        (-8.197, 0.642, None),
        (-6.85, 0.4, 1.94595),
        (16.108, 3.87, None),  # 20
        (0.0, 0.8, 1.5168),
        (0.0, 0.9, None),  # 22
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
