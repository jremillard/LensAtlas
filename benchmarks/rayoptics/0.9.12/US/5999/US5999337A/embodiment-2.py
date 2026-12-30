"""Camera lens, 7 elements, 5.45 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00049358, -4.9283e-07, 2.4892e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.075, 1.2, 1.6691),  # 1
    (4.483, 1.35, None),
    (7.5, 1.1, 1.69895),
    (3.894, 2.18, None),
    (11.798, 2.1, 1.84666),  # 5
    (-168.59, 2.13, None),
    (0.0, 3.21, None),
    (-19.5, 2.25, 1.816),
    (-6.892, 0.12, None),
    (23.37, 3.16, 1.60311),  # 10
    (-5.249, 1.2, 1.84666),
    (-34.871, 0.1, None),
    (11.592, 1.89, 1.804),
    (29.85, 4.01, None),
    (0.0, 5.0, 1.51633),  # 15
    (0.0, -0.001247653, None),  # 16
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
