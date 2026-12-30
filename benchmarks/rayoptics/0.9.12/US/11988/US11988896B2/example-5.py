"""Camera lens, 7 elements, 6.08291 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.898, 0.013, -0.034, 0.174, -0.537, 1.107, -1.58, 1.6, -1.163, 0.607),
    2: (21.147, -0.03, 0.025, 0.028, -0.113, 0.059, 0.352, -0.983, 1.327, -1.117),
    3: (16.981, -0.027, -0.051, 0.419, -1.27, 2.139, -1.733, -0.509, 3.023, -3.757),
    4: (3.368, -0.039, 0.342, -2.249, 9.731, -28.602, 59.102, -87.714, 94.476, -73.872),
    5: (79.145, -0.048, 0.428, -2.987, 13.156, -39.189, 82.057, -123.531, 135.129, -107.407),
    6: (95.0, -0.014, -0.045, 0.311, -1.413, 4.194, -8.429, 11.802, -11.717, 8.296),
    7: (-17.302, -0.085, 0.355, -1.93, 6.553, -14.95, 23.869, -27.351, 22.785, -13.825),
    8: (44.471, -0.043, 0.0, 0.012, -0.023, 0.003, 0.046, -0.08, 0.073, -0.042),
    9: (9.592, -0.051, 0.038, -0.021, 0.008, -0.002, 0.0, 0.0, 0.0, 0.0),
    10: (-69.231, -0.077, 0.032, -0.008, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-5.764, -0.002, -0.005, -0.003, 0.004, -0.002, 0.001, 0.0, 0.0, 0.0),
    12: (21.077, 0.048, -0.02, -0.002, 0.005, -0.003, 0.001, 0.0, 0.0, 0.0),
    13: (-30.344, -0.074, 0.027, -0.009, 0.003, -0.001, 0.0, 0.0, 0.0, 0.0),
    14: (-12.145, -0.037, 0.008, -0.001, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.33815, 0.974522, 1.5459),  # 1
    (9.04954, 0.04, None),
    (6.73902, 0.3, 1.6776),
    (3.83116, 0.414899, None),
    (26.9658, 0.357568, 1.5704),  # 5
    (257.243, 0.327213, None),
    (36.3661, 0.319, 1.6776),
    (17.2543, 0.544789, None),
    (11.3895, 0.483831, 1.5704),
    (6.38177, 0.323176, None),  # 10
    (2.59335, 0.729815, 1.5361),
    (20.2977, 0.814997, None),
    (-25.5797, 0.5, 1.5361),
    (2.80181, 0.339027, None),
    (0.0, 0.21, 1.5183),  # 15
    (0.0, 0.521157, None),  # 16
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
