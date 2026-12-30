"""Camera lens, 7 elements, 22.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -8.2634e-05, -2.3878e-06, 6.8109e-08, -9.4678e-10, 0.0),
    11: (1.06147, 0.00012882, -3.0284e-07, 3.6928e-08, -5.2978e-10, 4.0709e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (50.0, 1.0, 1.5163),  # 1
    (16.016, 0.1, None),
    (12.087, 1.5, 1.90366),
    (19.4401, 0.61, None),
    (0.0, 3.35, None),  # 5
    (-180.049, 3.02, 1.883),
    (-7.822, 0.8, 1.92286),
    (-17.146, 3.18, None),
    (-12.171, 0.8, 1.61293),
    (19.617, 4.98, 1.8514),  # 10
    (-13.785, 3.0, None),
    (-19.2046, 1.2, 1.4875),
    (38.4397, 9.53, None),
    (0.0, 1.3, 1.5168),
    (0.0, 0.492455, None),  # 15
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
