"""Zoom lens, 6 elements, 24 to 51 mm, f/4.3 to 9.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (6.11, 5.996209),
    2: (3.57, 13.362796),
    3: (0.75, 30.746753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.000438512, -6.90752e-06, 1.17444e-08, -8.86181e-09, 0.0),
    10: (0.0, 0.000152858, 6.30021e-07, 2.69504e-07, -1.03726e-08, 1.19202e-10),
    11: (0.0, -9.30986e-06, 2.89676e-06, -6.32871e-09, -9.44449e-10, 7.62569e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (10.219, 1.2, 1.581439),  # 1
        (13.571, 1.27, None),
        (-14.868, 0.9, 1.84666),
        (-40.303, 0.9, None),
        (0.0, 1.15, None),  # 5
        (-60.171, 1.3, 1.5247),
        (-170.146, 0.3, None),
        (20.055, 2.65, 1.522494),
        (-9.17, d9, None),
        (-36.514, 1.85, 1.5247),  # 10
        (-34.22, 4.95, None),
        (-7.533, 1.1, 1.712995),
        (-27.829, d13, None),  # 13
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
print(json.dumps(out))
