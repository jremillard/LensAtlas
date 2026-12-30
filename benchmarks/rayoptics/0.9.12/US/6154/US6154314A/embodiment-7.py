"""Zoom viewfinder, angular magnification 0.56 to 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (5.8026, 0.6),
    2: (2.9326, 3.3364),
    3: (1.5453, 5.7745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0298, -0.00098558, -1.9652e-05, 1.6763e-06, -2.2067e-07),
    4: (0.0218, 0.00026191, -1.7595e-05, 5.3141e-07, -7.1628e-08),
    5: (-0.0137, 3.1514e-05, 5.4653e-06, 9.4575e-06, -1.66e-06),
    6: (0.1181, 2.8536e-05, 5.0435e-05, 2.344e-05, -4.4028e-06),
    12: (-2.0058, -0.00021032, 4.1111e-06, -8.3856e-08, 6.3382e-10),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-8.8954, 1.0, 1.58423),  # 1
        (16.161, d2, None),
        (8.1551, 4.2737, 1.52542),
        (-6.9596, d4, None),
        (6.7865, 1.4674, 1.58423),  # 5
        (5.843, 0.92, None),
        (0.0, 12.0, 1.52542),
        (0.0, 1.6179, None),
        (0.0, -0.1, None),
        (10.373, 18.5, 1.52542),  # 10
        (0.0, 0.6557, None),
        (15.131, 3.0591, 1.49241),
        (-11.9141, 15.92, None),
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
out["fr"] = focal_length(build(table[11:13], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
