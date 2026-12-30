"""F-theta lens for aerial cameras, 37 mm F/2.8, 88.7 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.91925e-06, -8.30184e-10, 3.38411e-13, -1.04447e-16, 1.57829e-20),
    3: (0.0, -2.70174e-07, 4.88008e-10, -7.29139e-14, 2.636e-17, 7.83185e-20),
    10: (0.0, 1.01388e-06, 1.34702e-09, -9.50185e-12, 1.87555e-14, -1.44974e-17),
    12: (0.0, 8.15966e-07, -3.15451e-09, 5.80318e-11, -2.49301e-13, 5.19774e-16),
    19: (0.0, -1.09742e-05, -3.47223e-09, -2.89703e-12, 1.90193e-15, 0.0),
    25: (0.0, 1.96818e-06, -6.71647e-10, 1.77385e-13, 5.71892e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-156.26291, 5.0, 1.48899),  # 1
    (31.29737, 25.710059, None),
    (-43.81249, 15.0, 1.62261),
    (-57.15761, 2.0, None),
    (331.35575, 10.0, 1.76098),  # 5
    (-241.8791, 2.0, None),
    (70.01799, 7.779247, 1.62261),
    (-566.86342, 13.633405, None),
    (-140.55343, 5.0, 1.48899),
    (-57.90215, 2.0, None),  # 10
    (-117.48866, 5.0, 1.58701),
    (239.25983, 4.326788, None),
    (0.0, 4.150582, None),
    (-445.03509, 5.0, 1.65762),
    (32.13367, 5.631605, 1.65362),  # 15
    (-4255.68909, 2.0, None),
    (40.35081, 12.727917, 1.4983),
    (-35.02718, 2.0, None),
    (-55.7513, 5.0, 1.65762),
    (53.75525, 4.375314, None),  # 20
    (76.13685, 14.750083, 1.4983),
    (-36.93684, 2.0, None),
    (-60.91077, 5.0, 1.62366),
    (84.56671, 4.047927, None),
    (95.61004, 14.649946, 1.85415),  # 25
    (-66.94093, 6.222224, None),
    (-46.61453, 5.0, 1.83876),
    (-1571.31954, 9.994903, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = None  # this program cannot calculate it
out["h_0.05"] = None  # this program cannot calculate it
out["h_0.50"] = None  # this program cannot calculate it
out["h_1.00"] = None  # this program cannot calculate it
print(json.dumps(out))
