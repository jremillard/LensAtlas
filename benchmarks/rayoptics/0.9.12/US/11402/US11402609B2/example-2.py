"""Wide-angle lens, 4 elements, 2.38 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-6.13628, 0.00355948, -0.000157445, 2.70385e-06, -1.41667e-08),
    4: (-1.50056, 0.00572369, -8.99683e-05, -5.54533e-06, 2.76795e-07),
    8: (0.297397, -0.000541806, 3.01951e-07, 3.88254e-07, -3.56819e-08),
    9: (-0.746456, 0.00130352, -4.45592e-06, 4.03728e-07, -2.19383e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.213, 0.8, 1.9109),  # 1
    (5.656, 3.153, None),
    (10.382, 0.8, 1.6172),
    (4.495, 8.937, None),
    (0.0, 0.6, None),  # 5
    (10.312, 1.916, 1.9109),
    (-119.476, 2.463, None),
    (7.476, 2.385, 1.535),
    (-14.003, 2.5, None),
    (0.0, 0.3, 1.5163),  # 10
    (0.0, 2.0, None),
    (0.0, 0.5, 1.5163),
    (0.0, 0.895, None),  # 13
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
