"""Zoom viewfinder, angular magnification 0.413 to 1.359. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (13.6633, 1.0759, 9.9705),
    2: (4.3465, 10.2612, 10.102),
    3: (1.1056, 2.9243, 20.6798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.642426, 0.00025052, -1.6542e-07, -3.886e-11, -4.3582e-14),
    3: (-2.313504, -0.00033236, 8.8114e-08, -6.2886e-11, -5.1066e-15),
    5: (-0.042991, -0.00015251, -3.6057e-07, -1.0453e-10, -1.5191e-14),
    8: (-1.52186, -7.5011e-05, -7.0924e-07, 7.8646e-09, -6.5998e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-9.6366, 0.85, 1.58364),  # 1
        (79.9044, d2, None),
        (22.8102, 2.55, 1.49023),
        (-8.084, d4, None),
        (6.0636, 3.8569, 1.49023),  # 5
        (5.0458, d6, None),
        (22.015, 28.2625, 1.49023),
        (-9.4383, 17.0, None),
        (0.0, 0.0, None),  # 9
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
out["fo_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
out["fo_3"] = focal_length(build(table[0:6], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
