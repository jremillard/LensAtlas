"""Zoom viewfinder, angular magnification 0.4 to 1.54. RayOptics 0.9.12.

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
    1: (0.7165, 2.5976, 8.9643),
    2: (4.4523, 1.4784, 6.3491),
    3: (6.4168, 4.8183, 1.0434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.7757, 0.00010682, -2.2922e-06, 3.947e-08, -1.9498e-12),
    4: (-1.4369, -0.00053276, -3.9697e-05, 1.8773e-05, -1.7799e-06),
    7: (-2.0847, -0.00019164, 1.5882e-05, 9.7254e-07, -1.5916e-08),
    8: (-0.4188, 0.00028884, 1.969e-07, 1.3051e-06, 1.2906e-09),
    14: (1.003, -9.4555e-05, 4.0781e-07, -5.1764e-08, 8.0882e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (13.7724, 2.8695, 1.49241),  # 1
        (-16.3135, d2, None),
        (-18.6363, 0.85, 1.58423),
        (7.4811, d4, None),
        (-8.4576, 0.8, 1.58423),  # 5
        (80.2126, d6, None),
        (8.5109, 3.4, 1.49241),
        (-8.452, 1.6, None),
        (0.0, 17.4556, 1.52542),
        (0.0, 3.0655, None),  # 10
        (0.0, 1.1, None),
        (24.5365, 28.15, 1.52542),
        (0.0, 1.2, None),
        (16.8225, 2.3195, 1.49241),
        (-27.6475, 16.5, None),  # 15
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
out["fe"] = focal_length(build(table[8:15], first=9))
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
