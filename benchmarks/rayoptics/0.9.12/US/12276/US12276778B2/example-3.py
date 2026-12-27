"""US12276778B2/example-3: zoom lens, 15 elements, 17.515 to 48.508 mm, f/4.12 to 4.14. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d13, d16, d21, d23, d29
    1: (17.515, 4.12, 34.997, 1.361, 5.309, 2.054, 3.929, 13.5),
    2: (29.145, 4.12, 15.146, 3.441, 3.228, 2.199, 5.882, 22.103),
    3: (48.508, 4.141, 1.0, 5.67, 1.0, 3.507, 6.559, 34.624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.28583, 1.609e-05, -5.2772e-08, 2.31297e-10, -6.2025e-13, 5.735118e-16),
    4: (-0.271204, -1.2596e-06, -9.12418e-08, 2.75633e-10, -1.06841e-12, 8.62699e-16),
    15: (0.0, 1.4632e-05, -5.82008e-08, 3.04752e-10, -1.43865e-12, 6.93293e-26),
    20: (0.0, -2.12241e-05, -9.21986e-09, 7.94531e-10, -1.66169e-11, 8.4959e-14),
    21: (0.0, 1.258e-05, -1.93654e-07, 1.01152e-09, -1.83413e-11, 7.28746e-14),
    28: (0.0, -2.14708e-04, 6.30784e-07, -8.89048e-09, 6.68786e-11, -1.24425e-13),
    29: (0.0, -1.87918e-04, 7.04343e-07, -6.01436e-09, 4.52452e-11, -9.60495e-14),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (275.303, 1.5, (1.72916, 54.67)),  # 1
        (21.808, 3.337, None),
        (30.995, 1.2, (1.6935, 53.2)),
        (18.012, 9.487, None),
        (-68.965, 0.8, (1.7725, 49.62)),  # 5
        (1207.329, 0.2, None),
        (64.521, 4.899, (1.73037, 32.23)),
        (-98.338, d8, None),
        (30.306, 4.184, (1.68893, 31.16)),
        (-107.01, 1.27, None),  # 10
        (29.369, 3.916, (1.618, 63.39)),
        (-109.369, 0.8, (2.001, 29.13)),
        (57.158, d13, None),
        (0.0, 2.414, None),  # 14: stop
        (-28.584, 0.8, (1.8707, 40.73)),  # 15
        (-110.624, d16, None),
        (28.007, 1.0, (1.95375, 32.32)),
        (12.017, 5.913, (1.59282, 68.62)),
        (-83.123, 0.2, None),
        (24.109, 4.94, (1.61881, 63.85)),  # 20
        (-33.573, d21, None),
        (-171.483, 0.8, (1.95375, 32.32)),
        (24.394, d23, None),
        (63.824, 4.419, (1.92286, 20.88)),
        (-26.531, 0.2, None),  # 25
        (-50.61, 0.8, (1.95375, 32.32)),
        (39.132, 4.072, None),
        (-134.365, 1.2, (1.85135, 40.1)),
        (-909.265, d29, None),
        (0.0, 2.5, (1.5168, 64.2)),  # 30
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
