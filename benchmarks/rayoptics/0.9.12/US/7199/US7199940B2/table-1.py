"""US7199940B2/table-1: zoom lens, 15 elements, 9.17 to 86.4 mm, f/2.9 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d19, d24, d26, d30
    1: (9.17, 2.9, 3.8, 28.0445, 6.2596, 5.9789, 3.201, 1.02803),
    2: (14.0, 3.2, 10.5769, 21.0041, 4.4013, 10.0029, 3.1976, 1.02601),
    3: (40.0, 4.1, 26.0958, 8.6209, 2.2032, 16.8265, 6.4023, 1.00203),
    4: (86.4, 5.7, 31.7742, 2.1979, 1.6021, 32.7317, 4.6811, 0.951953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -6.1304e-05, -1.4325e-07, 1.9049e-09, -3.149e-11),
}  # fmt: skip


def rows(d5, d12, d19, d24, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.9674, 1.8, (1.84666, 23.78)),  # 1
        (57.77, 6.9, (1.64, 60.09)),
        (-449.0606, 0.1, None),
        (37.6081, 5.5, (1.49782, 82.52)),
        (146.3156, d5, None),  # 5
        (-383.8145, 1.2, (1.834, 37.17)),
        (11.0333, 4.95, None),
        (-27.739, 0.9, (1.816, 46.63)),
        (59.3532, 0.3, None),
        (25.1431, 3.75, (1.84666, 23.78)),  # 10
        (-25.127, 0.9, (1.713, 53.85)),
        (133.1648, d12, None),
        (50.4203, 1.6, (1.62004, 36.26)),
        (19.0995, 3.0, (1.49782, 82.52)),
        (-34.0289, 0.8, None),  # 15
        (0.0, 1.8, None),  # 16: stop
        (13.009, 3.6, (1.65844, 50.88)),
        (-16.3853, 2.0, (1.79952, 42.24)),
        (18.9993, d19, None),
        (21.2799, 3.1, (1.76802, 49.23)),  # 20
        (-24.3268, 0.1, None),
        (31.6627, 3.9, (1.48749, 70.24)),
        (-16.2608, 0.9, (1.834, 37.17)),
        (13.1942, d24, None),
        (17.1071, 2.9, (1.48749, 70.24)),  # 25
        (104.4871, d26, None),
        (0.0, 1.72, (1.54437, 70.51)),
        (0.0, 1.441, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
