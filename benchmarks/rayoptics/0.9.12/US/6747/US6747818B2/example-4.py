"""Document scanner lens, 38.90 mm, f/4.50, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1e-06  # of the object

POSITIONS = {  # d8
    1: (1.054218,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.31404e-05, -1.84115e-07, -6.12936e-10, 1.35889e-12),
    4: (0.0, -4.3214e-05, -2.17569e-07, 3.5037e-10, 8.11068e-12),
    7: (0.0, 6.36218e-05, -2.74719e-07, 1.09686e-09, -1.03521e-12),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.2, 1.5168),  # 1
        (0.0, 428.19, None),
        (38.353, 6.22, 1.84666),
        (24.257, 4.5, None),
        (69.817, 3.28, 1.48749),  # 5
        (-17.301, 42.65, None),
        (-18.025, 2.0, 1.53046),
        (0.0, d8, None),  # 8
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
