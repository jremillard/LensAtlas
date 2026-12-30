"""US6903343B2: Folded infrared telescope, wide field, 115 mm, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 4300.0  # nm
STOP = 22
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.77226817e-07, -1.7428883e-09, 4.24389417e-12, -5.27054288e-15),
    11: (0.0, -3.59703239e-06, -3.8294679e-08, -8.03908801e-12, -1.71066818e-15),
    14: (0.0, 1.58283387e-05, 6.43681508e-09, -9.90914423e-11, 3.10011482e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-32.7896987, 3.81, 1.406725),  # 1
    (-38.912403, 20.32, None),
    (158.869103, 5.08, 2.40996),
    (-372.432782, 12.746482, None),
    (282.563422, 5.08, 1.406725),  # 5
    (330.20338, 24.765, None),
    (0.0, -33.655, "mirror"),
    (-13.253593, -4.572, 3.42429),
    (-9.64988697, -11.43, None),
    (26.5270678, -5.08, 2.432024),  # 10
    (17.6195307, -16.383, None),
    (0.0, 11.557, "mirror"),
    (18.6912928, 5.08, 2.432024),
    (70.9276938, 0.254, None),
    (10.6805578, 2.54, 1.406725),  # 15
    (6.858, 6.35, None),
    (0.0, 0.508, 2.512965),
    (0.0, 3.556, 2.512965),
    (0.0, 0.508, None),
    (0.0, 0.508, 1.661534),  # 20
    (0.0, 0.889, None),
    (0.0, 0.0, None),
    (0.0, 0.508, 1.661534),
    (0.0, 24.13, None),
    (0.0, 0.762, 3.42429),  # 25
    (0.0, 0.0, None),  # 26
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
