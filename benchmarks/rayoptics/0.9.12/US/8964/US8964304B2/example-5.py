"""US8964304B2/example-5: zoom lens, 7 elements, 4.16 to 31.55 mm, f/3.26 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (4.16, 3.26, 1.33, 15.16, 4.47, 1.8),
    2: (6.69, 3.72, 2.6, 7.73, 4.83, 3.53),
    3: (16.19, 4.81, 12.74, 2.22, 8.25, 5.53),
    4: (31.55, 5.77, 21.54, 0.7, 13.42, 3.7),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, 2.57466e-07, 0.0, -1.68159e-08, 0.0, 2.84318e-10, 0.0, 0.0),
    5: (-0.581193, -2.37232e-04, 1.90222e-05, -9.25797e-05, 2.26531e-05, 0.0, -4.57466e-07, 0.0, -2.81239e-08, 0.0, 8.37155e-10),
    8: (-1.44022, 0.0, -2.99313e-04, 0.0, -1.75512e-04, 0.0, 7.18376e-07, 0.0, -4.35454e-06, 0.0, 0.0),
    9: (0.0, 0.0, -4.77281e-04, 0.0, -1.85557e-04, 0.0, -1.97197e-05, 0.0, 0.0, 0.0, 0.0),
    11: (0.0120325, 0.0, -1.5093e-04, 0.0, 4.17933e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-0.266156, -1.52365e-03, 5.49882e-04, 0.0, -1.15577e-05, 0.0, 2.64659e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, 5.79508e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.389, 0.7, (2.16434, 24.1)),  # 1
        (16.101, 3.26, (1.804, 46.6)),
        (124.243, d3, None),
        (-50.894, 0.7, (1.864, 40.6)),
        (4.542, 1.76, None),  # 5
        (8.348, 1.51, (1.95906, 17.5)),
        (16.651, d7, None),
        (4.707, 1.59, (1.62263, 58.2)),
        (-12.958, 0.6, None),
        (5.434, 0.75, (1.94595, 18)),  # 10
        (3.135, 0.7, None),
        (0.0, d12, None),  # 12: stop
        (9.686, 1.97, (1.4971, 81.6)),
        (-45.782, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
print(json.dumps(out))
