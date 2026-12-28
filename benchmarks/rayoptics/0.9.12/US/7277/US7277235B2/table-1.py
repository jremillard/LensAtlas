"""US7277235B2/table-1: zoom lens, 16 elements, 18.5 to 130.94 mm, f/3.8 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d21, d30
    1: (18.5, 3.8, 2.61, 24.56, 8.01, 38.09841),
    2: (69.99, 3.8, 32.84, 7.36, 2.48, 63.056026),
    3: (130.94, 5.9, 43.56, 1.5, 1.1, 73.107991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.0, 1.3478e-05, -4.1953e-08, 2.5392e-10, -1.1821e-12, 2.5331e-15),
    28: (-1.0, 2.7098e-05, -2.6979e-09, 4.4079e-10, -5.1507e-12, 1.7994e-14),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.5788, 1.3, (1.84666, 23.78)),  # 1
        (62.9349, 8.0, (1.62041, 60.29)),
        (-959.3109, 0.1, None),
        (52.1972, 5.3104, (1.63854, 55.38)),
        (154.0444, d5, None),  # 5
        (512.7257, 0.1, (1.55389, 38.09)),
        (253.6448, 1.0, (1.8061, 40.94)),
        (14.3723, 5.5584, None),
        (-31.2202, 1.0, (1.804, 46.58)),
        (35.7077, 0.2, None),  # 10
        (29.2887, 4.8, (1.84666, 23.78)),
        (-23.7594, 0.35, None),
        (-20.8706, 1.0, (1.834, 37.17)),
        (-99.6658, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (32.8767, 2.8, (1.497, 81.61)),
        (-122.8806, 0.1, None),
        (37.4982, 2.8002, (1.48749, 70.24)),
        (976.1324, 8.445, None),
        (-26.4571, 1.0, (1.84666, 23.78)),  # 20
        (-75.5039, d21, None),
        (35.9134, 5.167, (1.51633, 64.14)),
        (-42.6826, 0.5998, None),
        (-394.9746, 4.5688, (1.51823, 58.96)),
        (-23.1325, 0.8638, None),  # 25
        (-21.8212, 1.0, (1.804, 46.58)),
        (-301.1549, 0.05, (1.55389, 38.09)),
        (-101.3732, 1.0, None),
        (-76.2405, 3.2, (1.48749, 70.24)),
        (-26.5516, d30, None),  # 30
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
