"""US8976459B2/example-3: zoom lens, 13 elements, 4.39 to 21.07 mm, f/1.36 to 2.29. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d22, d24
    1: (4.39, 1.36, 0.3, 17.0, 1.61, 5.24),
    2: (9.61, 1.78, 6.14, 5.2, 4.86, 7.37),
    3: (21.07, 2.29, 15.0, 1.13, 13.36, 6.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.19427e-04, -1.16157e-05, 4.01539e-07, -8.23559e-09),
    7: (0.0, -6.50094e-05, -9.25392e-06, 2.05789e-07, -4.87518e-09),
    13: (0.0, -1.15414e-04, 6.29834e-07, -4.11279e-08, 1.80602e-09),
    14: (0.0, 1.74009e-04, -5.35941e-07, 6.50009e-08, 0.0),
    22: (0.0, -2.75896e-05, 5.94155e-07, -2.17593e-08, 0.0),
    23: (0.0, -4.81549e-05, 9.02919e-08, -5.56984e-10, 0.0),
}  # fmt: skip


def rows(d3, d11, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.919, 0.6, (1.94595, 17.98)),  # 1
        (20.0, 4.24, (1.7725, 49.6)),
        (179.565, d3, None),
        (105.653, 0.4, (1.883, 40.76)),
        (6.403, 4.32, None),  # 5
        (-23.75, 0.4, (1.7432, 49.34)),
        (43.631, 0.6, None),
        (-48.825, 1.24, (1.94595, 17.98)),
        (-25.872, 0.1, None),
        (26.14, 1.15, (1.94595, 17.98)),  # 10
        (75.727, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (8.636, 2.47, (1.85135, 40.1)),
        (-317.607, 0.3, None),
        (9.833, 0.48, (2.00069, 25.46)),  # 15
        (6.76, 0.4, (1.92286, 18.9)),
        (6.356, 2.63, None),
        (-42.216, 0.4, (1.8081, 22.76)),
        (10.044, 1.86, (1.59201, 67.02)),
        (-18.46, 0.37, None),  # 20
        (-18.83, 1.12, (1.8061, 40.92)),
        (-11.933, d22, None),
        (10.575, 2.97, (1.497, 81.54)),
        (70.0, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
