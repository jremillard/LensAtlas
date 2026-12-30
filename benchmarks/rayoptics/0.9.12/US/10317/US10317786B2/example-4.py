"""Projection lens, 30 elements, 7.967 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 50
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (10.976, 4.2149e-06, -1.4362e-09, 8.7441e-13, 8.878e-17, 0.0),
    36: (0.0, 1.9713e-05, -1.0138e-08, 2.4708e-11, -1.5376e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.112, 7.9, 1.70154),  # 1
    (43.804, 29.561, None),
    (130.651, 5.7, 1.834),
    (39.769, 8.976, None),
    (125.558, 9.0, 1.83404),  # 5
    (36.363, 15.989, None),
    (279.73, 2.9, 1.834),
    (52.127, 18.257, None),
    (-32.08, 3.1, 1.84666),
    (-141.499, 8.808, None),  # 10
    (-68.384, 10.115, 1.91082),
    (-51.302, 0.475, None),
    (-246.942, 16.259, 1.90366),
    (-68.128, 4.015, None),
    (92.259, 13.086, 1.834),  # 15
    (541.44, 39.548, None),
    (0.0, 50.0, 1.5168),
    (0.0, 3.733, None),
    (-73.815, 1.8, 1.60342),
    (41.16, 2.464, None),  # 20
    (57.269, 8.836, 1.437),
    (-52.7, 0.3, None),
    (42.87, 10.194, 1.437),
    (-108.726, 0.3, None),
    (64.778, 2.2, 1.8061),  # 25
    (29.789, 2.717, None),
    (35.096, 14.696, 1.437),
    (-38.697, 0.72, None),
    (-46.455, 2.3, 1.8061),
    (-122.121, 0.3, None),  # 30
    (42.96, 11.002, 1.437),
    (-60.09, 1.029, None),
    (-78.059, 2.4, 1.62004),
    (26.796, 12.039, None),
    (-41.411, 5.038, 1.8086),  # 35
    (-25.425, 3.0, None),
    (178.536, 6.668, 1.85478),
    (-102.167, 3.0, None),
    (39.256, 7.007, 1.80518),
    (91.921, 8.403, None),  # 40
    (0.0, 21.199, None),
    (-30.878, 4.677, 1.5168),
    (-24.301, 2.304, None),
    (-22.518, 1.9, 1.8061),
    (1605.845, 6.495, None),  # 45
    (-41.742, 7.695, 1.91082),
    (-27.309, 9.364, None),
    (1508.773, 10.612, 1.58913),
    (-42.53, 53.3, None),
    (0.0, 13.1, None),  # 50
    (234.415, 5.693, 1.437),
    (-45.001, 2.049, None),
    (-42.064, 1.7, 1.8061),
    (58.563, 1.078, None),
    (42.918, 8.945, 1.437),  # 55
    (-38.922, 2.849, None),
    (83.03, 5.65, 1.59282),
    (-185.037, 10.742, None),
    (-26.025, 2.2, 1.8061),
    (1271.718, 2.931, None),  # 60
    (-343.902, 13.374, 1.55032),
    (-32.154, 0.3, None),
    (4109.328, 8.508, 1.80518),
    (-72.118, 16.0, None),
    (0.0, 85.0, 1.5168),  # 65
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),
    (0.0, 1.5, None),  # 68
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
