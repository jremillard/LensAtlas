"""US12809140B2/example-14: zoom lens, 17 elements, 16.45 to 290.57 mm, f/3.51 to 6.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (16.45, 3.51, 0.6969, 40.948, 1.3719, 7.1721, 13.9982),
    2: (58.95, 4.89, 30.8204, 16.0154, 2.6532, 3.7213, 42.7516),
    3: (290.57, 6.3, 79.5164, 0.6958, 4.9377, 1.1933, 60.7246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-2.1459386, 1.7081642e-05, -1.7029249e-07, 1.8047322e-09, 6.7606046e-12, -6.3552347e-14),
    23: (-2.7184757, 1.9084997e-05, -1.4387782e-07, 1.715314e-10, 4.0861729e-11, -2.6058293e-13),
    24: (-2.4754475, 1.7856096e-05, 2.9359207e-08, -1.856617e-09, 4.5301083e-11, -2.9883765e-13),
    25: (-2.1613188, 3.862993e-05, 5.6798728e-08, -2.935275e-09, 6.1454547e-11, -4.0764188e-13),
    26: (4.0000055, 3.4542208e-05, -3.4941202e-07, -7.2737424e-10, 4.0320238e-11, -2.0673951e-13),
    27: (-1.41786677, 4.5858005e-05, -4.4332905e-07, 1.9947914e-09, -1.0155472e-11, 1.3601677e-13),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (186.1876, 1.4983, (1.99905, 26.95)),  # 1
        (93.9015, 5.7271, (1.55046, 73.47)),
        (-460.3288, 0.1001, None),
        (93.9197, 4.0726, (1.72952, 56.24)),
        (460.901, d5, None),  # 5
        (3548.5546, 0.962, (1.80847, 48.19)),
        (23.4067, 4.5848, None),
        (577.7664, 0.7794, (1.73459, 55.75)),
        (21.6491, 0.0998, None),
        (21.9965, 3.4985, (1.96376, 16.81)),  # 10
        (44.9093, 2.7827, None),
        (-76.3544, 0.7135, (1.82754, 46.24)),
        (-221.6756, d13, None),
        (25.338, 3.7724, (1.61326, 36.67)),
        (-180.4135, 4.8857, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (23.1199, 4.639, (1.43644, 90.83)),
        (-29.2633, 0.6405, (2, 24.49)),
        (100.5362, 0.1001, None),
        (24.6099, 3.6524, (1.49455, 81.98)),  # 20
        (-57.2343, d21, None),
        (-36.5187, 0.643, (1.55505, 72.77)),
        (25.732, d23, None),
        (18.2501, 4.3439, (1.72856, 56.29)),
        (-42.2736, 1.1934, None),  # 25
        (-486.1921, 0.6464, (1.84999, 43.63)),
        (20.2766, 8.0917, None),
        (48.9931, 7.0331, (1.84304, 22.85)),
        (-15.1421, 0.6758, (1.9193, 36.85)),
        (-94.3498, 0.524, None),  # 30
        (-52.4668, 0.681, (2.00001, 17.84)),
        (85753.1876, d32, None),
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
