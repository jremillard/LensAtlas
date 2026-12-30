"""Viewfinder of the reversed Galilean type, angular magnification 0.497. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11
    1: (2.5979, 0.3903),
    2: (1.481, 1.5072),
    3: (0.3642, 2.6241),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, 0.00012781213, 3.3916325e-08, -6.818871e-07, 1.5180126e-09, -2.5461082e-09, 7.1843071e-14, 3.133292e-12, -9.2571812e-14, 7.7601042e-15, 2.4166066e-16, 2.8597582e-16, 3.2632909e-17, -4.6134365e-19, 2.6595365e-19, 1.9917991e-20, 1.451303e-21, -9.2859072e-22),
    2: (0.0, 0.00010896181, 3.1020704e-08, 6.3505929e-07, -3.8006352e-09, -3.0763775e-09, -1.3512862e-11, -1.8008269e-10, 2.7227488e-13, 3.0994857e-14, 8.3946662e-15, -1.0730875e-15, 1.1024037e-16, -4.2926324e-17, 2.3304409e-19, 1.7317258e-19, 1.1068164e-21, 1.3117029e-20),
    12: (0.0, 0.00048899136, 0.0, -6.7717564e-06, 0.0, 4.7236905e-08, 0.0, -1.4832593e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0005272474, 0.0, -6.6372869e-06, 0.0, 4.6529961e-08, 0.0, -1.2235504e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-91.4527, 1.0875, 1.56006),  # 1
        (17.2182, 2.5621, None),
        (-183.5815, 0.7, 1.76882),
        (45.9096, 0.7364, None),
        (0.0, 7.645, 1.70155),  # 5
        (0.0, 7.645, 1.70155),
        (0.0, 0.0687, None),
        (-4622.88, 0.6916, 1.89286),
        (31.7097, d9, None),
        (23.6366, 3.906, 1.95375),  # 10
        (-33.4635, d11, None),
        (-28.3764, 0.5699, 1.63351),
        (-62.9653, 0.3658, None),
        (0.0, 1.0, 1.5168),
        (0.0, 17.5, None),  # 15
        (0.0, 0.0, None),  # 16
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre_1"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["dioptre_2"] = 1000 / focus(lens)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["dioptre_3"] = 1000 / focus(lens)
print(json.dumps(out))
