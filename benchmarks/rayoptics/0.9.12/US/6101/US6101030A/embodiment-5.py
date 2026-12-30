"""Zoom viewfinder with real image, 0.34 to 0.93 times. RayOptics 0.9.12.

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
    1: (7.58312, 4.80557, 1.20438),
    2: (1.34064, 5.7585, 6.49392),
    3: (1.02969, 0.74445, 11.81893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00036216, -2.1729e-05, 1.7968e-06, -4.5886e-08),
    3: (0.0, -0.0010079, -6.5869e-06, -3.976e-06, 7.7143e-08),
    5: (0.0, -0.00063934, 1.6565e-05, -1.9303e-06, 1.7487e-07),
    12: (0.0, -0.00013789, 6.2661e-06, -3.3805e-07, 6.1695e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-42.1932, 1.0, 1.58423),  # 1
        (6.9597, d2, None),
        (4.6704, 3.0, 1.49241),
        (6.5577, d4, None),
        (10.2805, 2.9556, 1.49241),  # 5
        (-9.5709, d6, None),
        (0.0, 13.75, 1.52542),
        (0.0, 1.8837, None),
        (0.0, 0.0, None),
        (11.0941, 29.5, 1.52542),  # 10
        (0.0, 1.8404, None),
        (13.2336, 2.1, 1.49241),
        (-52.5839, 16.5, None),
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
