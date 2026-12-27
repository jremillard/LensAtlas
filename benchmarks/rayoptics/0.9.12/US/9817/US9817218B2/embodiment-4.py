"""US9817218B2/embodiment-4: zoom lens, 13 elements, 16.48 to 33.95 mm, f/4.11 to 4.09. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d15, d17, d24
    1: (16.48, 4.11, 36.061, 4.623, 2.3, 24.119),
    2: (24.0, 4.09, 16.605, 4.623, 2.3, 32.348),
    3: (33.95, 4.09, 3.527, 4.132, 2.791, 42.572),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.0, 1.9907e-05, -3.0641e-08, 2.6112e-11, -1.0865e-14, 1.04e-18),
    2: (-0.4941, 1.2154e-05, 4.0288e-08, -6.4534e-11, -6.2405e-14, 0.0),
    5: (-0.9493, 1.6838e-05, -1.6203e-08, -3.7605e-12, 2.9705e-13, -2.3084e-16),
    13: (0.0, -1.2148e-05, -2.5966e-08, 9.5143e-12, -1.812e-13, 0.0),
    16: (0.0, -3.8995e-05, 4.6688e-08, 6.5982e-10, 6.4493e-13, 0.0),
    17: (0.0, -4.0206e-05, 1.1291e-07, 4.0421e-10, -8.7453e-14, 0.0),
    23: (0.0, -3.7142e-05, 3.094e-07, -1.7715e-09, 1.6105e-12, 0.0),
    24: (0.0, 7.9921e-08, 3.6337e-07, -2.1972e-09, 5.0729e-12, 0.0),
}  # fmt: skip


def rows(d9, d15, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1500.0, 2.8, (1.77173, 49.2)),  # 1
        (22.588, 7.199, None),
        (50.601, 1.8, (1.83945, 42.7)),
        (25.233, 0.15, (1.53699, 41.7)),
        (27.185, 10.64, None),  # 5
        (-44.437, 1.7, (1.80831, 46.5)),
        (-89.064, 0.763, None),
        (85.163, 3.665, (2.00912, 29.1)),
        (-158.649, d9, None),
        (-90.12, 1.388, (1.57124, 56)),  # 10
        (-55.727, 0.9, None),
        (0.0, 1.371, None),  # 12: stop
        (24.392, 2.679, (1.74688, 49.3)),
        (17.205, 6.0, (1.49845, 81.5)),
        (-45.779, d15, None),  # 15
        (190.436, 2.486, (1.48914, 70.3)),
        (-44.1, d17, None),
        (365.493, 0.9, (1.80831, 46.5)),
        (12.943, 3.929, (1.49845, 81.6)),
        (28.735, 1.945, None),  # 20
        (26.493, 6.888, (1.49845, 81.6)),
        (-17.042, 2.832, None),
        (-36.926, 1.642, (1.77767, 47.1)),
        (62.046, d24, None),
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
