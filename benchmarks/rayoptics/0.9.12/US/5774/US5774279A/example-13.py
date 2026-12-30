"""Camera lens, 7 elements, 3.28 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000282853, -2.31874e-05, -5.4779e-07, 2.5554e-08),
    6: (0.0, 0.00199625, 8.75142e-05, 1.7348e-05, 0.0),
    12: (0.0, 0.00356447, -4.85901e-05, 4.55959e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.049, 1.2, 1.492),  # 1
    (3.1, 2.56, None),
    (0.0, 1.7, 1.492),
    (0.0, 1.0, None),
    (-3.666, 2.5, 1.492),  # 5
    (-3.25, 2.1, None),
    (0.0, 2.5, None),
    (6.4, 2.4, 1.60311),
    (-6.4, 0.5, None),
    (-5.031, 1.2, 1.583),  # 10
    (4.806, 2.6, 1.492),
    (-4.401, 1.0, None),
    (0.0, 1.0, 1.51633),
    (0.0, 3.011172, None),  # 14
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
