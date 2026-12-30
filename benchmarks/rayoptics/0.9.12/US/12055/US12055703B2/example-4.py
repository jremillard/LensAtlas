"""Eyepiece for an electronic viewfinder, 2 elements, 21.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7
    1: (15.66, 3.055),
    2: (16.093, 2.623),
    3: (16.618, 2.097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.000308279, 1.04626e-05, -1.94268e-07, 2.03695e-09),
    7: (0.0, -4.77431e-05, 3.86916e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.5231),  # 1
        (0.0, 1.35, None),
        (0.0, d3, None),
        (-11.8756, 1.7, 1.6355),
        (-47.5094, 0.1, None),  # 5
        (16.7894, 1.5014, 1.5316),
        (-10.9428, d7, None),
        (0.0, 0.8, 1.49171),
        (0.0, 16.0, None),
        (0.0, 0.0, None),  # 10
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
