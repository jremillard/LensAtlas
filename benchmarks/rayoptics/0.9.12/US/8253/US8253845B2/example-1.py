"""US8253845B2/example-1: zoom lens, 9 elements, 5.15 to 24.11 mm, f/3.72 to 6.16. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.15, 3.72, 0.3, 9.023, 3.942, 3.427),
    2: (11.14, 4.46, 4.831, 2.503, 3.338, 6.91),
    3: (24.11, 6.16, 9.943, 0.601, 12.658, 3.909),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-2.48309896, 3.58815557e-03, -1.86523615e-02, 1.57809864e-02, -1.20833516e-02, 2.00848774e-03, 2.24549843e-03, -1.45484897e-03, 2.63150745e-04),
    15: (-2.24024416, 3.60195185e-03, -1.13481606e-02, 1.79315959e-02, -1.5281759e-02, 4.66269367e-03, 9.87875708e-04, -1.05009095e-03, 2.12482748e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.0877, 0.63, (1.94595, 17.98)),  # 1
        (14.943, 2.35, (1.83481, 42.71)),
        (0.0, d3, None),
        (292.8689, 0.54, (1.90366, 31.32)),
        (4.82, 1.68, None),  # 5
        (0.0, 0.51, (1.834, 37.16)),
        (8.7482, 0.2, None),
        (7.0431, 2.0, (1.94595, 17.98)),
        (41.8545, d9, None),
        (0.0, 0.8, None),  # 10: stop
        (3.843, 3.01, (1.60311, 60.64)),
        (-16.036, 0.59, (1.92286, 18.9)),
        (0.0, 0.2, None),
        (5.7045, 0.89, (1.60596, 26.92)),
        (3.4351, d15, None),  # 15
        (11.5943, 1.82, (1.58913, 61.14)),
        (0.0, d17, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 0.0, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
