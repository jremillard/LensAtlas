"""US11966030B2/example-5: zoom lens, 11 elements, 32.972 to 80.123 mm, f/4.64 to 6.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d7, d15, d19
    1: (32.972, 4.64, 26.579, 3.26, 2.471),
    2: (51.398, 4.96, 10.203, 5.351, 13.552),
    3: (80.123, 6.82, 1.567, 6.132, 35.647),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    10: (0.0, 8.4920932e-05, -1.764748e-07, 1.6500597e-07, 6.9139011e-08, -2.3300086e-08, 1.9163258e-09, -5.5644267e-11),
    11: (0.0, 1.4039088e-04, -1.8591463e-06, 1.1655413e-06, -1.2697382e-07, 2.3071068e-09, 4.0206908e-10, -2.62144e-11),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.76613, 1.15, (1.95375, 32.32)),  # 1
        (30.82121, 3.192, None),
        (68.91678, 1.0, (1.58313, 59.46)),
        (23.31262, 6.127, None),
        (0.0, 0.96, (1.48749, 70.39)),  # 5
        (24.28656, 6.175, (1.91082, 35.25)),
        (199.51444, d7, None),
        (16.68949, 4.957, (1.497, 81.61)),
        (-46.07, 0.1, None),
        (-38.36541, 2.192, (1.5866, 59.01)),  # 10
        (-64.49761, 3.002, None),
        (0.0, 3.003, None),  # 12: stop
        (-55.10725, 0.85, (1.67003, 47.2)),
        (17.65797, 5.649, (1.497, 81.61)),
        (-17.65797, d15, None),  # 15
        (42.35716, 0.85, (1.72916, 54.67)),
        (27.14128, 12.5, None),
        (-18.97503, 0.85, (1.91082, 35.25)),
        (-32.6769, d19, None),
        (0.0, 6.236, (1.92119, 23.96)),  # 20
        (-127.881, 18.775, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 1.127, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
print(json.dumps(out))
