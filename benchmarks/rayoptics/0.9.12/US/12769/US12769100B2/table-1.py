"""US12769100B2/table-1: zoom lens, 20 elements, 28.826 to 291.04 mm, f/3.96 to 7.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d29, d31, d36
    1: (28.826, 3.956, 1.0, 26.604, 5.465, 2.007, 14.707, 13.48),
    2: (91.616, 6.481, 26.471, 7.182, 3.155, 9.382, 7.333, 39.911),
    3: (291.04, 7.3, 64.763, 1.5, 3.682, 2.011, 14.704, 51.627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.91257e-05, 3.57478e-07, -4.50778e-09, 3.03813e-11, -8.60639e-14),
    12: (0.0, -3.3869e-05, 3.16607e-07, -3.7749e-09, 2.34826e-11, -5.99509e-14),
    23: (0.0, 3.58183e-06, 5.31183e-09, -4.02828e-10, -7.31492e-13, 1.78838e-14),
    24: (0.0, -1.25123e-05, -7.99504e-08, 1.39265e-09, -1.76144e-11, 1.58253e-14),
    25: (0.0, 6.77947e-06, -9.97616e-08, 1.67233e-09, -1.93561e-11, 1.86596e-14),
}  # fmt: skip


def rows(d5, d12, d23, d29, d31, d36):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.356, 1.2, (1.8707, 40.73)),  # 1
        (59.577, 7.014, (1.437, 95.1)),
        (-1123.684, 0.2, None),
        (57.808, 6.162, (1.497, 81.61)),
        (860.818, d5, None),  # 5
        (143.279, 1.0, (1.8707, 40.73)),
        (16.91, 5.527, None),
        (-1188.523, 0.81, (1.744, 44.72)),
        (14.619, 8.006, (1.77047, 29.74)),
        (-51.218, 2.345, None),  # 10
        (-22.579, 1.0, (1.61881, 63.85)),
        (-120.804, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (34.319, 2.816, (1.85451, 25.15)),
        (-818.123, 1.011, None),  # 15
        (66.784, 4.561, (1.5168, 64.2)),
        (-220.158, 0.254, None),
        (39.827, 3.571, (1.497, 81.61)),
        (-31.396, 0.8, (2.001, 29.13)),
        (33.554, 1.987, None),  # 20
        (24.476, 0.8, (1.83481, 42.72)),
        (15.315, 4.3, (1.51633, 64.06)),
        (-78.619, d23, None),
        (58.886, 2.929, (1.61881, 63.85)),
        (-33.653, 0.7, None),  # 25
        (-45.908, 0.8, (2.001, 29.13)),
        (53.654, 0.744, None),
        (45.214, 3.637, (1.72047, 34.71)),
        (-31.465, d29, None),
        (48.763, 0.8, (1.755, 52.32)),  # 30
        (22.441, d31, None),
        (-151.448, 4.524, (1.85451, 25.15)),
        (-22.48, 0.8, (1.72916, 54.67)),
        (-430.647, 4.404, None),
        (-27.393, 1.0, (1.72916, 54.67)),  # 35
        (-103.271, d36, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
print(json.dumps(out))
