"""US11187877B2/example-7: zoom lens, 32 elements, 9.229 to 709.308 mm, f/1.76 to 3.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, d10, d13, d23, d25, d33, d48, d57
    1: (9.229, 1.76, 2.245, 1.32, 294.345, 0.402, 3.455, 7.488, 7.25),
    2: (44.705, 1.77, 30.532, 92.5, 134.555, 18.65, 25.53, 7.382, 7.356),
    3: (709.308, 3.65, 120.97, 72.545, 4.095, 4.059, 100.097, 7.401, 7.337),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (0.0, -1.8505954e-21, 4.0660287e-07, -6.479624e-09, 8.4021729e-10, -4.5016908e-11, 4.3463315e-13, 3.5919548e-14, -8.9257498e-16),
    25: (0.0, -7.1721817e-22, 1.6421968e-07, -5.6511999e-09, 1.7414539e-10, 7.4176985e-13, -9.7299399e-14, 1.1281878e-15, -4.4848875e-19),
    29: (0.0, 6.6507804e-22, -2.8081272e-07, -8.0962001e-09, 2.8172499e-10, -1.6052722e-12, -1.0541094e-13, 2.1399424e-15, -1.0917621e-17),
}  # fmt: skip


def rows(d10, d13, d23, d25, d33, d48, d57):
    """Surfaces 1 to 60: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1892.42907, 4.4, (1.84992, 37.71)),  # 1
        (365.52063, 1.81, None),
        (357.33464, 23.177, (1.43387, 95.18)),
        (-703.60857, 31.664, None),
        (364.13054, 15.364, (1.43387, 95.18)),  # 5
        (0.0, 0.12, None),
        (320.15574, 16.942, (1.43387, 95.18)),
        (0.0, 3.128, None),
        (189.45973, 14.049, (1.43875, 94.94)),
        (415.55313, d10, None),  # 10
        (793.69122, 1.812, (1.54929, 75.98)),
        (4893.00789, 2.0, (1.73472, 54.19)),
        (675.3093, d13, None),
        (967.7906, 2.8, (1.90366, 31.31)),
        (55.27747, 7.824, None),  # 15
        (-84.3495, 1.6, (2.001, 29.13)),
        (305.5504, 7.804, None),
        (-62.15573, 1.6, (1.95375, 32.32)),
        (124.84735, 7.207, (1.89286, 20.36)),
        (-74.22165, 0.12, None),  # 20
        (978.33694, 7.469, (1.80518, 25.43)),
        (-51.64316, 1.62, (1.804, 46.58)),
        (2336.90084, d23, None),
        (169.55767, 8.578, (1.497, 81.54)),
        (-208.69266, d25, None),  # 25
        (137.11723, 11.071, (1.437, 95.1)),
        (-174.66925, 2.0, (1.5927, 35.31)),
        (-608.2982, 0.25, None),
        (185.10125, 9.034, (1.437, 95.1)),
        (-197.06629, 0.12, None),  # 30
        (247.85127, 2.0, (1.8, 29.84)),
        (93.80992, 11.42, (1.437, 95.1)),
        (-222.68936, d33, None),
        (0.0, 5.102, None),  # 34: stop
        (-191.63395, 1.4, (1.7725, 49.6)),  # 35
        (63.58653, 0.12, None),
        (44.07496, 4.782, (1.80518, 25.42)),
        (152.92031, 2.343, None),
        (-175.44424, 1.4, (1.48749, 70.24)),
        (70.86539, 8.564, None),  # 40
        (-50.82343, 3.638, (1.8044, 39.59)),
        (61.25982, 8.269, (1.80518, 25.43)),
        (-46.73188, 0.323, None),
        (-50.94211, 1.812, (1.95375, 32.32)),
        (56.43861, 7.2, (1.72916, 54.68)),  # 45
        (-73.10134, 0.12, None),
        (220.54577, 12.048, (1.738, 32.26)),
        (-220.54577, d48, None),
        (184.90304, 18.833, (1.67003, 47.23)),
        (-103.66824, 0.12, None),  # 50
        (147.89059, 1.4, (1.95375, 32.32)),
        (44.92805, 0.622, None),
        (44.67021, 11.234, (1.51633, 64.14)),
        (-64.76032, 0.12, None),
        (66.2947, 5.442, (1.48749, 70.24)),  # 55
        (-66.2947, 1.564, (1.95375, 32.32)),
        (0.0, d57, None),
        (0.0, 33.0, (1.60863, 46.6)),
        (0.0, 14.2, (1.51633, 64.14)),
        (0.0, 10.382, None),  # 60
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
