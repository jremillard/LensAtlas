"""US10451856B2/table-1: zoom lens, 23 elements, 5.133 to 92.891 mm, f/1.89 to 7.7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d9, d18, d23, d29, d32
    1: (5.133425, 1.89, 0.8, 38.8, 18.2062, 1.67221, 1.39869),
    2: (92.89055, 7.695727, 39.0, 0.6, 0.875, 7.59, 12.8121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.54e-05, 4.64e-07, -1.7e-09, 0.0),
    13: (0.0, 1.1101e-05, 2.9185e-07, 2.0422e-09, 0.0),
    14: (0.0, -5.06e-05, -6.25e-07, 6.04e-09, 0.0),
    15: (0.0, -3.8e-05, -5.2e-08, 1.58e-09, 0.0),
    21: (0.0, 3.42e-05, -3.7e-07, 2.46e-09, 0.0),
    22: (0.0, 3.96e-05, -3.9e-07, 3.09e-09, 0.0),
    26: (-0.2607, 5.1841e-06, 7.4082e-07, 1.3314e-09, -1.68e-10),
    27: (0.0, 1.1e-04, -6.2e-07, -2.4e-08, 0.0),
    28: (0.0, 8.75e-06, -8e-07, -3.9e-09, 0.0),
    29: (0.0, 2.23e-05, 4.34e-07, -1.8e-09, 0.0),
}  # fmt: skip


def rows(d9, d18, d23, d29, d32):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (161.3073, 1.2, (1.7725, 49.62353)),  # 1
        (49.60646, 9.788782, (1.437001, 95.09901)),
        (710.2828, 0.15, None),
        (74.48715, 4.819162, (1.437001, 95.09901)),
        (275.5854, 0.15, None),  # 5
        (59.7132, 4.621579, (1.437001, 95.09901)),
        (170.0633, 0.15, None),
        (46.48597, 6.114953, (1.437001, 95.09901)),
        (508.9558, d9, None),
        (4500.0, 0.8, (2.001003, 29.13422)),  # 10
        (18.75952, 1.906669, None),
        (70.3387, 1.0, (1.851348, 40.10384)),
        (19.76707, 4.701764, None),
        (-28.6413, 1.0, (1.497103, 81.55838)),
        (49.45975, 0.621654, None),  # 15
        (83.00385, 0.75, (1.437001, 95.09901)),
        (31.02174, 2.199724, (2.000694, 25.45794)),
        (390.0118, d18, None),
        (23.97392, 1.885876, (1.922859, 20.88308)),
        (-163.238, 0.676691, None),  # 20
        (-53.1582, 1.0, (1.83441, 37.28453)),
        (38.95801, 1.907673, None),
        (0.0, d23, None),  # 23: stop
        (15.70347, 3.192011, (1.437001, 95.09901)),
        (-33.9593, 0.2, None),  # 25
        (9.567328, 3.101081, (1.497103, 81.55838)),
        (-152.006, 0.2, None),
        (166.7255, 2.185762, (1.68893, 31.16001)),
        (8.079782, d29, None),
        (19.54246, 1.661524, (2.000694, 25.45794)),  # 30
        (-28.9042, 0.75, (2.002723, 19.31684)),
        (28.9042, d32, None),
        (-57.3666, 0.75, (2.104199, 17.01815)),
        (14.56482, 2.374102, (1.620409, 60.34296)),
        (-9.07861, 0.75, (1.592703, 35.44502)),  # 35
        (-30.7845, 3.159549, None),
        (-104.337, 2.13109, (2.104199, 17.01815)),
        (-8.61595, 0.75, (2.001003, 29.13422)),
        (227.1092, 0.2, None),
        (21.11847, 1.764363, (2.104199, 17.01815)),  # 40
        (1071.543, 1.234498, None),
        (0.0, 0.6, (1.516798, 64.19733)),
        (0.0, 2.7744, None),
        (0.0, 0.5, (1.516798, 64.19733)),
        (0.0, 0.4, None),  # 45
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
