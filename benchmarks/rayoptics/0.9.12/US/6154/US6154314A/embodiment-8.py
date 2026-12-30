"""Zoom viewfinder, angular magnification 0.52 to 0.93. RayOptics 0.9.12.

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
    1: (5.7256, 0.5915),
    2: (2.7645, 3.1703),
    3: (1.3323, 5.4803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0019, -0.0016308, -5.7533e-05, 4.359e-06, -1.0068e-06),
    4: (0.0198, -2.3932e-06, -3.1963e-05, -1.1912e-07, -1.1871e-07),
    5: (-0.0071, 0.00034406, 1.5239e-06, 5.3625e-06, -1.3708e-06),
    6: (0.1238, 0.00058122, -1.1524e-05, 2.524e-05, -4.1229e-06),
    12: (-2.0826, -0.00018796, 3.5615e-06, -5.2833e-08, 2.1222e-11),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-9.15054, 0.9255, 1.58423),  # 1
        (15.9413, d2, None),
        (10.4761, 4.035, 1.52542),
        (-5.8587, d4, None),
        (8.3407, 1.4749, 1.58423),  # 5
        (7.0769, 0.9512, None),
        (0.0, 12.0, 1.52542),
        (0.0, 1.9886, None),
        (0.0, -0.1, None),
        (9.9922, 18.933, 1.52542),  # 10
        (0.0, 1.3841, None),
        (17.3947, 2.9191, 1.49241),
        (-12.2131, 15.92, None),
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
