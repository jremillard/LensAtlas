"""Capsule endoscope objective, 4 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it
DISTANCE = 16.957  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.0011806, 0.00060847, 0.00011648, 1.1526e-05, -3.1849e-07, -5.5674e-07, -1.9003e-07, -4.4059e-08, -6.254e-09, 3.8526e-10, 6.0256e-10, 1.8528e-10, 1.0491e-11, -3.7667e-12, -6.3129e-13, -1.3027e-13, -2.5007e-15, 3.8559e-15),
    4: (-1.0, 0.030189, 0.029023, -0.0011704, -0.0001145, 0.0038652, 0.0045996, 0.0032054, 0.0015331, 0.00044516, -5.1892e-05, -0.0002061, -0.00021831, -0.00019444, -3.3983e-05, -2.3424e-07, -1.2454e-07, 0.0, 3.9978e-20),
    10: (-1.0, 0.0062958, -0.006049, 0.0038647, 0.0013835, 9.1107e-05, -0.00012677, -7.7351e-05, -2.3361e-05, -8.6265e-08, 5.3226e-06, 4.332e-06, 2.3286e-06, 8.4037e-07, 3.8252e-08, -2.8889e-07, -3.6116e-07, -1.7141e-08, 0.0),
    11: (-1.0, 0.040413, 0.011306, 0.0028963, 0.0016035, 0.0009461, 0.00040676, 9.5714e-05, -3.5343e-05, -6.5696e-05, -5.5364e-05, -3.5172e-05, -1.7641e-05, -5.8258e-06, 8.5904e-07, 3.9596e-06, 1.5778e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.2579, 1.4971, 1.575),  # 1
    (8.7517, 5.8627, None),
    (21.0846, 1.1291, 1.53039),
    (1.2635, 1.2642, None),
    (0.0, 0.3829, None),  # 5
    (-21.3026, 2.1301, 1.804),
    (-3.0244, 0.1873, None),
    (7.5453, 1.4255, 1.804),
    (-7.1995, 0.1865, None),
    (2.6921, 1.5813, 1.53039),  # 10
    (-4.0858, 0.1871, None),
    (0.0, 1.0199, 1.5592),
    (0.0, 0.0, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
