"""US10690895B2/example-14: zoom lens, 16 elements, 12.34 to 98.412 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d21, d24
    1: (12.34, 4.078, 0.503, 55.517, 1.864, 20.122),
    2: (34.991, 4.08, 15.348, 11.892, 10.536, 11.45),
    3: (98.412, 4.083, 52.984, 1.708, 14.506, 7.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-9.0113, 1.019e-05, -3.4485e-08, 6.5676e-11, -5.532e-14),
    7: (-0.2292, 1.0226e-05, 2.6993e-08, -3.5447e-10, 1.6036e-12),
    14: (0.0, 4.8386e-06, 1.6207e-07, 9.4568e-10, 0.0),
    15: (0.0, 5.7409e-05, 1.8471e-07, 1.3158e-09, 0.0),
    21: (0.0, 3.5256e-06, 3.2055e-09, 0.0, 0.0),
    24: (0.1042, -3.2305e-05, -1.0747e-07, -1.6505e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d21, d24):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.558, 2.2, (1.85478, 24.8)),  # 1
        (60.691, 6.423, (1.497, 81.54)),
        (440.007, 0.15, None),
        (73.906, 5.103, (1.6516, 58.55)),
        (304.702, d5, None),  # 5
        (657.311, 1.8, (1.8061, 40.92)),
        (15.035, 9.898, None),
        (-30.07, 1.2, (1.497, 81.54)),
        (26.309, 5.063, (1.92119, 23.96)),
        (-185.12, 0.995, None),  # 10
        (-54.904, 1.2, (2.00069, 25.46)),
        (-298.087, d12, None),
        (0.0, 0.942, None),  # 13: stop
        (24.194, 3.775, (1.58313, 59.38)),
        (-77.521, 1.308, None),  # 15
        (183.306, 1.0, (1.883, 40.76)),
        (24.629, 3.694, (1.497, 81.54)),
        (-54.78, 1.177, None),
        (40.868, 1.0, (2.001, 29.13)),
        (24.665, 5.337, (1.497, 81.54)),  # 20
        (-19.586, d21, None),
        (-186.897, 2.495, (1.75211, 25.05)),
        (-14.655, 1.0, (1.7432, 49.34)),
        (14.081, d24, None),
        (30.309, 7.34, (1.497, 81.54)),  # 25
        (-20.357, 1.4, (1.92286, 20.88)),
        (-31.754, 24.567, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
