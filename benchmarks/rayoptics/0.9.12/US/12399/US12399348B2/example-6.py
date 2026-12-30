"""Miniature camera lens, 5 elements, 2.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.099  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-93.1121, -0.28904, -0.44901, -0.85335, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (15.2584, -0.60827, -6.1879, 36.238, -134.44, 298.08, -267.57, 0.0, 0.0, 0.0),
    4: (-88.8751, 0.7733, -9.2915, 34.858, -174.85, 884.33, -3175.0, 7403.0, -9668.9, 5224.5),
    5: (18.4831, 1.2842, -4.8828, 2.5233, 45.38, -228.41, 572.89, -890.45, 852.47, -373.34),
    6: (-4.175, -0.59668, 0.37938, -1.1803, 18.597, -74.162, 127.39, -121.78, 83.177, -33.925),
    7: (-7.0648, -0.37506, 0.876, -3.1807, 10.209, -17.05, 6.9388, 16.477, -22.332, 8.3082),
    8: (2.1991, 0.32754, 0.11116, -2.148, 8.6864, -19.051, 26.371, -23.194, 11.872, -2.6905),
    9: (-2.2799, 0.21394, -2.1122, 7.6183, -18.004, 28.52, -29.527, 19.162, -7.0252, 1.1009),
    10: (-0.9812, -0.49607, 0.47131, -0.56712, 0.55573, -0.37986, 0.1727, -0.050185, 0.0085256, -0.00064564),
    11: (-3.9158, -0.12791, 0.038482, 0.0055971, -0.019139, 0.014684, -0.0065545, 0.0017622, -0.00026277, 1.6652e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.014, None),  # 1
    (7.4724, 0.37, 1.55),
    (-20.3821, 0.0929, None),
    (5.3472, 0.22, 1.55),
    (-4.4514, 0.02, None),  # 5
    (1.4054, 0.22, 1.68),
    (1.0945, 0.2796, None),
    (-1.961, 0.87, 1.55),
    (-0.5874, 0.02, None),
    (1.17, 0.3362, 1.67),  # 10
    (0.5146, 0.5621, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3201, None),  # 13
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
