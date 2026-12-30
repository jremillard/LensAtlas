"""Zoom viewfinder with real image, 0.33 to 0.9 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.18575, 5.27357, 1.20018),
    2: (2.09201, 5.75266, 6.81482),
    3: (1.04875, 0.85165, 12.7591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00029818, -4.3284e-06, 4.6673e-07, -1.2519e-08),
    3: (0.0, -0.00093192, 6.7272e-05, -1.1702e-05, 5.1686e-07),
    5: (0.0, -0.00039469, -2.4546e-05, 2.6062e-06, -4.7309e-08),
    12: (0.0, -9.7128e-05, 5.0576e-06, -2.7701e-07, 4.8685e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-29.0551, 1.0, 1.58423),  # 1
        (7.2683, d2, None),
        (5.5692, 3.588, 1.49241),
        (10.447, d4, None),
        (13.1537, 3.5121, 1.49241),  # 5
        (-9.5776, d6, None),
        (0.0, 13.75, 1.52542),
        (0.0, 2.5529, None),
        (0.0, -1.0, None),
        (11.6047, 29.5, 1.52542),  # 10
        (0.0, 2.3657, None),
        (14.8811, 2.1, 1.49241),
        (-36.1329, 16.5, None),
        (0.0, 0.0, None),  # 14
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
table = rows(*POSITIONS[1])
out["f_e"] = focal_length(build(table[9:13], first=10))
out["f_2"] = focal_length(build(table[2:4], first=3))
out["f_3"] = focal_length(build(table[4:6], first=5))
out["f_123W"] = focal_length(build(table[0:6], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
