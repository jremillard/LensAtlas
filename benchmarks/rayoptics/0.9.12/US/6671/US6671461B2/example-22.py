"""Zoom viewfinder with a picture inside, 7 elements, 0.71 to 2.031 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.3076, 1.149, 11.9688),
    2: (6.0828, 6.5799, 8.7628),
    3: (3.0961, 16.8299, 1.4995),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.296, 2.42034e-05, -4.03294e-07, -3.85761e-10),
    3: (-0.2523, -0.000140079, 9.09631e-08, -7.25698e-09),
    4: (-0.0226, 2.34829e-05, 6.60458e-07, -6.09388e-09),
    6: (-0.0504, -0.000107083, 1.32744e-06, -4.22406e-09),
    8: (0.1637, 5.8902e-05, 2.51165e-07, 1.03528e-08),
    9: (0.0039, -3.04882e-06, 4.78283e-07, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    14: (0.0, 3.35581e-05, -1.60128e-07, 0.0),
    15: (0.0, 7.31972e-05, 9.93972e-09, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (94.9717, 0.9721, 1.58423),  # 1
        (9.3965, d2, None),
        (9.8091, 4.2874, 1.52542),
        (-25.4274, d4, None),
        (-16.9121, 1.0, 1.58423),  # 5
        (15.204, d6, None),
        (40.9744, 3.5824, 1.52542),
        (-14.7461, 0.5, None),
        (21.4998, 28.4133, 1.52542),
        (0.0, 1.8195, None),  # 10
        (0.0, 2.3065, None),
        (15.5002, 15.7893, 1.52542),
        (-35.0088, 1.9666, None),
        (27.5692, 5.086, 1.52542),
        (-16.2713, 16.9035, None),  # 15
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
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
