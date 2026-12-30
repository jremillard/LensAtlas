"""Zoom viewfinder, angular magnification 0.75 to 1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.0, 8.22, 4.3967),
    2: (5.4383, 4.5522, 3.6261),
    3: (8.9952, 3.5489, 1.0726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.5687, 3.4692e-05, 3.6402e-08, -2.3523e-09, 1.374e-11),
    4: (-7.0701, 0.0016823, -5.5245e-05, 1.4212e-06, -1.7785e-08),
    5: (-0.1402, 0.00021767, -2.6608e-05, 1.7239e-06, 2.7839e-08),
    7: (-3.8529, -0.0006185, -3.0526e-05, 1.5408e-06, -2.4826e-08),
    8: (-1.1926, -0.00045785, -1.4255e-05, 7.0625e-08, -2.8914e-09),
    12: (0.0, 0.00014482, -1.0162e-05, 0.0, 0.0),
    14: (0.0, -7.0138e-05, 7.6184e-08, 0.0, 0.0),
    15: (0.0, -5.0608e-05, 9.2944e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.143, 4.4307, 1.49241),  # 1
        (-93.857, d2, None),
        (-45.0222, 1.0, 1.58423),
        (7.6983, d4, None),
        (-7.4452, 1.0, 1.58423),  # 5
        (-22.1783, d6, None),
        (-39.5745, 3.5608, 1.49241),
        (-7.3936, 0.5, None),
        (13.5435, 30.5567, 1.52542),
        (-30.8357, 1.8124, None),  # 10
        (0.0, 1.9579, None),
        (-966.4532, 17.5877, 1.52542),
        (-15.664, 1.4555, None),
        (26.8635, 3.5178, 1.52542),
        (-30.0042, 15.765, None),  # 15
        (0.0, 0.0, None),  # 16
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
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["f3"] = focal_length(build(table[4:6], first=5))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
