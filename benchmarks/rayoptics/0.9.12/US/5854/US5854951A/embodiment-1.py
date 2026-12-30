"""Camera viewfinder with two magnifications, 0.50 and 0.56 times, 4 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (30.507, 1.0),
    2: (28.9339, 2.5727),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (1.0, 9.3987e-05, -1.6295e-06, 6.6035e-09),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-186.7059, 4.0, 1.6968),  # 1
        (-19.3597, 2.0, None),
        (14.3443, 21.3509, 1.51633),
        (-28.0, 0.1, None),
        (0.0, d5, None),  # 5
        (21.0074, 3.0, 1.6968),
        (-20.4099, d7, None),
        (-14.2906, 1.0, 1.65844),
        (-67.572, 8.0, None),  # 9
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
out["focal_length_eyepiece_1"] = focal_length(build(table[5:9], first=6))
table = rows(*POSITIONS[2])
out["focal_length_eyepiece_2"] = focal_length(build(table[5:9], first=6))
out["angular_magnification_1"] = None  # this program cannot calculate it
print(json.dumps(out))
