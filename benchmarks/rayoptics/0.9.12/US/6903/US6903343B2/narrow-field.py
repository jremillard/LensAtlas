"""US6903343B2: Folded infrared telescope, narrow field, 264 mm, F/4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 4300.0  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.71138, 7.81079515e-09, -8.67331508e-12, 7.68734099e-15, -2.08584022e-18),
    3: (0.0, 3.08940027e-07, 4.75218291e-10, -2.88647494e-12, 6.84051841e-15),
    9: (0.0, 2.3387594e-06, 1.58414295e-07, -4.26312941e-11, -5.80066272e-15),
    11: (0.0, 1.58283387e-05, 6.43681508e-09, -9.90914423e-11, 3.10011482e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 76.2, None),  # 1
    (-236.797214, -68.58, "mirror"),
    (-414.972972, 43.18, "mirror"),
    (88.9, 2.54, 1.406725),
    (315.464863, 11.8803445, None),  # 5
    (640.53263, 2.54, 2.432024),
    (63.1424701, 11.43, None),
    (-14.9414164, 3.81, 2.432024),
    (-13.0228127, 30.48, None),
    (18.6912928, 5.08, 2.432024),  # 10
    (70.9276938, 0.254, None),
    (10.6783998, 2.54, 1.406725),
    (6.858, 6.35, None),
    (0.0, 0.508, 2.512965),
    (0.0, 3.556, 2.512965),  # 15
    (0.0, 0.563118, None),
    (0.0, 0.508, 1.661534),
    (0.0, 0.889, None),
    (0.0, 0.0, None),
    (0.0, 0.508, 1.661534),  # 20
    (0.0, 24.13, None),
    (0.0, 0.762, 3.42429),
    (0.0, 0.0, None),  # 23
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
