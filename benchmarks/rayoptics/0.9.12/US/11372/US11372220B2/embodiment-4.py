"""Folded mirror tele lens for a phone camera, 21.387 mm, f/1.88. RayOptics 0.9.12.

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
    1: (0.0, -0.00063617, 0.00011804, -1.6882e-05, 1.3958e-06, -7.0618e-08, 2.2221e-09, -4.2126e-11, 4.3928e-13, -1.9302e-15),
    2: (0.0, -0.00092119, 0.00013671, -2.0129e-05, 1.7913e-06, -9.389e-08, 2.9184e-09, -4.9705e-11, 3.6214e-13, 0.0),
    4: (-0.69359, -0.00048424, 0.00016302, -1.8095e-05, 1.1263e-06, -4.0384e-08, 8.5572e-10, -1.092e-11, 9.068e-14, -5.0725e-16),
    5: (-0.18369, -0.00010583, 4.3606e-05, -4.7314e-06, 2.778e-07, -9.5805e-09, 1.9744e-10, -2.4829e-12, 2.0019e-14, -1.0246e-16),
    6: (-0.69359, -0.00048424, 0.00016302, -1.8095e-05, 1.1263e-06, -4.0384e-08, 8.5572e-10, -1.092e-11, 9.068e-14, -5.0725e-16),
    7: (0.0, -0.00092119, 0.00013671, -2.0129e-05, 1.7913e-06, -9.389e-08, 2.9184e-09, -4.9705e-11, 3.6214e-13, 0.0),
    8: (0.67416, 0.00043696, -0.0038076, 0.0054419, -0.0044781, 0.0022144, -0.00067402, 0.00012367, -1.2562e-05, 5.4315e-07),
    9: (0.0, -0.00092119, 0.00013671, -2.0129e-05, 1.7913e-06, -9.389e-08, 2.9184e-09, -4.9705e-11, 3.6214e-13, 0.0),
    10: (0.0, -0.010628, -0.039146, 0.063655, -0.06165, 0.037779, -0.014695, 0.0035115, -0.00046949, 2.6866e-05),
    11: (0.0, -0.021578, -0.0094905, 0.011019, -0.0065575, 0.0022129, -0.00036373, 5.1476e-07, 8.5376e-06, -8.6063e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.17695, 3.478, 1.5444),  # 1
    (-71.08517, 0.375, None),
    (0.0, 1.191, None),
    (-11.37815, 0.831, 1.5444),
    (-14.67556, -0.831, "mirror"),  # 5
    (-11.37815, -1.566, None),
    (-71.08517, -3.138, 1.5444),
    (-7.6677, 3.138, "mirror"),
    (-71.08517, 1.313, None),
    (7.16843, 1.0, 1.5346),  # 10
    (3.27047, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.36, None),  # 13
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
