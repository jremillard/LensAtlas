"""Eyepiece, 3 elements, 82 to 76.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.401, 3.265),
    2: (0.508, 4.158),
    3: (3.37, 1.296),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.941e-05, 6.138e-08),
    2: (0.0, 1.926e-05, 0.0),
    4: (0.0, 4.206e-05, -1.605e-08),
    5: (0.0, -2.541e-06, 0.0),
    6: (0.0, -1.444e-05, 1.427e-07),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-29.767, 2.0, 1.58547),  # 1
        (293.051, d2, None),
        (20.337, 4.056, 1.49176),
        (-28.722, d4, None),
        (29.331, 4.5, 1.58547),  # 5
        (17.345, 15.23, None),
        (0.0, 0.0, None),  # 7
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
