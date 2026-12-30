"""Folded mirror tele lens for a phone camera, 24.905 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.529, -0.00062901, 3.4168e-05, -3.4702e-06, 1.4835e-07, -5.492e-09, 1.6169e-10, -3.0181e-12, 3.1415e-14, -1.3973e-16),
    2: (30.0, -0.0014427, 0.00010034, -8.6991e-06, 4.1404e-07, -1.1381e-08, 1.8342e-10, -1.5993e-12, 5.9711e-15, 2.2069e-19),
    4: (-0.03992, -0.00052361, 0.00016401, -1.5444e-05, 8.6025e-07, -2.9107e-08, 6.1144e-10, -7.8567e-12, 5.6898e-14, -1.7843e-16),
    5: (-0.025868, -9.4519e-05, 3.2085e-05, -2.7875e-06, 1.3755e-07, -4.3225e-09, 8.8522e-11, -1.1437e-12, 8.4098e-15, -2.663e-17),
    6: (-0.03992, -0.00052361, 0.00016401, -1.5444e-05, 8.6025e-07, -2.9107e-08, 6.1144e-10, -7.8567e-12, 5.6898e-14, -1.7843e-16),
    7: (30.0, -0.0014427, 0.00010034, -8.6991e-06, 4.1404e-07, -1.1381e-08, 1.8342e-10, -1.5993e-12, 5.9711e-15, 2.2069e-19),
    8: (1.52, -0.002811, -0.0011434, 0.0020087, -0.0026024, 0.0020089, -0.00098937, 0.00030362, -5.2055e-05, 3.7892e-06),
    9: (30.0, -0.0014427, 0.00010034, -8.6991e-06, 4.1404e-07, -1.1381e-08, 1.8342e-10, -1.5993e-12, 5.9711e-15, 2.2069e-19),
    10: (-0.31031, -0.026792, 0.06294, -0.21601, 0.40099, -0.4539, 0.31688, -0.13275, 0.030474, -0.0029338),
    11: (-0.583, -0.016255, -0.00082956, 0.0026795, -0.0030682, 0.0020902, -0.00087099, 0.00021654, -2.9477e-05, 1.6888e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.42342, 2.733, 1.5163),  # 1
    (-89.64793, -0.326, None),
    (0.0, 2.089, None),
    (-9.05885, 0.596, 1.5806),
    (-11.88089, -0.596, "mirror"),  # 5
    (-9.05885, -1.763, None),
    (-89.64793, -2.206, 1.5163),
    (-5.20986, 2.206, "mirror"),
    (-89.64793, 0.9, None),
    (-1.80816, 1.288, 1.9019),  # 10
    (-3.49686, 0.199, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.62, None),  # 13
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:11], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
