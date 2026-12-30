"""Camera lens, 6 elements, 13.12 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.66  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -0.0130571, 0.00107357, 1.1391e-06, -3.23336e-06, -1.01049e-06, 0.0),
    8: (0.0, -0.0105055, 0.00104691, -3.89159e-05, -5.44432e-07, 2.59956e-08, 0.0),
    9: (0.0, 0.00811468, -0.000675729, 3.07488e-05, -1.29401e-07, -2.06278e-08, 0.0),
    10: (0.0, 0.00389314, 0.000126901, -2.57098e-05, 1.67415e-06, -3.5022e-08, 0.0),
    11: (0.0, -0.00673863, 0.000257932, -4.04258e-06, -1.83896e-08, 1.37821e-09, -1.37275e-11),
    12: (0.0, -0.00631402, 0.000243612, -8.06405e-06, 1.82462e-07, -2.06718e-09, 7.8347e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.027, 0.71, 1.804),  # 1
    (13.112, 0.91, None),
    (0.0, 0.39, None),
    (5.762, 0.88, 1.90043),
    (276.886, 0.22, 1.76182),  # 5
    (4.087, 2.12, None),
    (-8.544, 0.66, 1.6707),
    (-25.539, 0.54, None),
    (-7.071, 1.28, 1.6356),
    (-5.018, 0.48, None),  # 10
    (7.499, 1.9, 1.535),
    (9.164, 5.19, None),  # 12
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
