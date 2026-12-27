"""US10852535B2/example-3: zoom lens, 14 elements, 22.42 to 47.07 mm, f/2.05 to 3.22. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d16, d23
    1: (22.42, 2.05, 28.31, 32.46, 12.66, 13.65, 0.5),
    2: (47.07, 3.22, 6.74, 1.85, 1.59, 39.14, 38.26),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-7.1271449, -5.2066671e-05, 2.0837597e-05, -6.8781461e-07, 6.5879516e-09, 8.7884315e-11, -1.6907823e-12, 0.0, 0.0),
    2: (-9.5150005, -5.4765446e-05, 1.9900794e-05, -6.976588e-07, 6.1544108e-09, 1.1446136e-10, -2.0639924e-12, 0.0, 0.0),
    17: (0.0, 0.0, 3.5313538e-07, 0.0, -1.1401863e-07, 0.0, 4.5688395e-10, 0.0, -7.9325572e-13),
    18: (0.0, 0.0, 5.42494e-06, 0.0, -1.1945183e-07, 0.0, 4.586812e-10, 0.0, -8.8476257e-13),
}  # fmt: skip


def rows(d6, d11, d14, d16, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-86.8543, 5.4, (1.491, 57.58)),  # 1: stop
        (-91.5913, 1.5002, None),
        (187.3568, 2.6626, (1.6993, 51.11)),
        (31.3583, 16.0871, None),
        (-76.1939, 1.6495, (1.497, 81.61)),  # 5
        (90.6936, d6, None),
        (-623.567, 3.0094, (1.5927, 35.31)),
        (234.2998, 4.8231, (1.79952, 42.24)),
        (-157.3778, 0.2997, None),
        (86.89, 4.2023, (1.834, 37.16)),  # 10
        (1187.0706, d11, None),
        (88.9944, 4.9804, (1.651, 56.24)),
        (-107.6741, 1.3491, (1.8, 29.84)),
        (377.3119, d14, None),
        (70.24, 4.0253, (1.57135, 52.95)),  # 15
        (-185.5424, d16, None),
        (150.7223, 1.5, (1.8061, 40.88)),
        (44.5626, 5.9329, None),
        (-24.4333, 1.5655, (1.72151, 29.23)),
        (41.3753, 8.0139, (1.497, 81.61)),  # 20
        (-33.1564, 0.2991, None),
        (141.0514, 8.7428, (1.5927, 35.31)),
        (-36.0156, d23, None),
        (101.7173, 6.257, (1.497, 81.61)),
        (-88.0449, 16.8, None),  # 25
        (0.0, 35.54, (1.51633, 64.14)),
        (0.0, 0.027, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
