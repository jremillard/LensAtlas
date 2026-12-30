"""Zoom lens, 6 elements, 6.53 to 18.62 mm, f/2.85 to 5.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.87, 8.08, 0.78, 0.508495),
    2: (5.64, 9.4, 3.2, 0.503109),
    3: (1.76, 11.87, 6.5, 0.518525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000413083, -4.83873e-05, 2.33841e-06, -5.78318e-08, 6.1214e-10),
    2: (0.0, -0.00012086, -7.21766e-05, 5.59379e-07, 6.10667e-08, -3.89134e-09),
    5: (0.0, -0.000835685, -2.88843e-05, 2.78967e-07, 4.6262e-08, 0.0),
    6: (0.0, 0.00112264, -3.69323e-05, 2.07708e-06, 0.0, 0.0),
    11: (0.0, -0.00637919, -0.000868521, 0.000175763, -1.81334e-05, 6.69964e-07),
    12: (0.0, -0.00730892, -2.10278e-05, 2.87743e-05, -2.65878e-06, 7.84503e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (43.555, 0.72, 1.8208),  # 1
        (4.963, 2.29, None),
        (9.306, 1.16, 1.94595),
        (14.402, d4, None),
        (7.337, 1.82, 1.5225),  # 5
        (-6.921, 1.42, None),
        (-14.459, 0.79, 2.1312),
        (34.369, 1.24, None),
        (-16.691, 1.21, 1.53172),
        (-5.203, d10, None),  # 10
        (-18.207, 1.2, 1.5247),
        (34.022, d12, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
