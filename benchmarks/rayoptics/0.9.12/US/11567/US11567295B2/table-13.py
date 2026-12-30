"""Wide-angle lens, 7 elements, 2.37 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    3: (-3.816, 0.017099, -0.0012596, 0.00067157, -0.0017083, 0.00073207, -0.00013196, 8.9166e-06, 0.0),
    4: (15.2006, 0.042552, -0.0015587, 0.0095554, -0.0097902, 0.0051169, -0.0012551, 0.00010047, 0.0),
    8: (9.9422, -0.013347, -0.030059, 0.089005, -0.19948, 0.23261, -0.14486, 0.036013, 0.0),
    9: (-4.9912, -0.092811, 0.054039, -0.041365, 0.0030106, 0.014794, -0.0093306, 0.0016875, 0.0),
    10: (-75.3275, -0.081982, 0.062652, -0.062777, 0.026428, 0.00074994, -0.0036577, 0.00079317, 0.0),
    11: (-8.8842, 0.0009848, 0.02969, -0.035001, 0.021789, -0.0080323, 0.0017231, -0.0001656, 0.0),
    12: (-0.2246, -0.043945, 0.042248, -0.035018, 0.025457, -0.01139, 0.0027142, -0.00027346, 0.0),
    13: (99.99, -0.046774, 0.019127, -0.0033715, -0.0024504, 0.00276, -0.00083285, 7.8995e-05, 0.0),
    14: (-94.2261, -0.049648, -0.029445, 0.026524, -0.010861, 0.0024328, -0.0002725, 1.1903e-05, 0.0),
    15: (-4.5822, -0.05733, 0.01052, -0.0002188, -4.493, 0.0008, 0.00010018, -9.2552e-06, 3.3049e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.6411, 1.0, 1.77),  # 1
    (2.2335, 1.6565, None),
    (19.1567, 0.37, 1.54),
    (9.8609, 0.3703, None),
    (28.4417, 2.1697, 1.8),  # 5
    (-3.5124, 0.03, None),
    (0.0, 0.0851, None),
    (5.4977, 1.3555, 1.54),
    (-1.8793, 0.035, None),
    (-8.151, 0.3842, 1.66),  # 10
    (2.7122, 0.3052, None),
    (6.9782, 0.6408, 1.54),
    (-51.5951, 1.1361, None),
    (5.8745, 0.4856, 1.54),
    (2.6651, 0.1827, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5422, None),  # 17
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
