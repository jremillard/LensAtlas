"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0036772145, -0.0017394321, 0.00050613802, -0.00077842783, -0.00013937288, 5.5792526e-05, 7.2375511e-06, 7.2180784e-06),
    7: (-1.0, 0.0018826424, -0.0016529237, -0.0030513283, 0.00064270281, 0.00025283385, -0.00016759346, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 0.0017270468, -0.0060662635, 0.00063232117, -0.00016781281, -3.5356384e-05, 5.2235885e-05, 1.3186518e-05, -1.0937991e-05),
    10: (-1.0, 0.0016111077, 0.0037710753, 0.00011186519, -0.00023094975, -7.6821948e-05, 3.9274522e-05, 0.0, 0.0),
    11: (-1.0, -0.0032264468, 0.0088080607, 0.0011771203, -0.0021788291, -0.00091906575, 0.00036106312, 0.0, 0.0),
    12: (-1.0, -0.016340241, 0.015962307, -0.0055481006, -0.0016271278, -0.00020117402, 0.00016266229, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.1016, 1.00005, 1.5891),  # 1
    (3.1717, 1.59333, None),
    (8.6687, 3.7, 1.883),
    (-5.4486, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-5.2309, 0.7, 1.6336),
    (7.1135, 0.15, None),
    (4.0188, 2.30004, 1.5339),
    (-4.2339, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-12.0189, 0.6, None),
    (-12.0608, 0.70002, 1.6336),
    (0.0, 3.0, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.09153, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
