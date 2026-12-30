"""Miniature camera lens, 6 elements, 4.3 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.17831, -0.021934635, 0.004219299, -0.015887837, 0.007976132, -0.00902109, 0.004966689, 0.0),
    2: (6.3106, -0.025457294, -0.042088316, 0.037886796, 0.003026054, -0.01317537, 0.004153446, 0.0),
    3: (6.6644, 0.030882229, -0.035647414, 0.011114565, 0.046591725, -0.025116707, -0.001108178, 0.0),
    4: (192.24, -0.014057792, 0.011578454, -0.12915465, 0.074088661, 0.015431448, -0.014939657, 0.0),
    5: (19.722, -0.11496567, 0.010179103, -0.037419568, -0.036385914, 0.088211946, -0.030531183, 0.0),
    6: (-27.882, -0.005310952, 0.039270068, -0.13981764, 0.20257355, -0.12988371, 0.031894976, 0.0),
    7: (-163.62, 0.005305586, -0.019371935, 0.064438541, -0.058358156, 0.000817637, 0.026732357, -0.01177596),
    8: (36131.0, -0.005613936, -0.075757339, 0.12605251, -0.098747539, 0.04160728, -0.006900826, 0.0),
    9: (-43.92, 0.15052473, -0.28755607, 0.39257954, -0.43952428, 0.30505825, -0.11603145, 0.017938761),
    10: (-7.6009, -0.094041027, 0.21197524, -0.26330437, 0.17390316, -0.065257012, 0.0127, -0.000974),
    11: (-18.531, -0.094041027, 0.030814711, -0.003089248, 0.0001102, 5.17e-05, 1.89e-06, -1.89e-06),
    12: (-10.942, -0.13823219, 0.015875917, -0.002696107, 0.000177706, 3.03e-06, -6.24e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.007, 0.394, 1.663967),  # 1
    (4.174, 0.059, None),
    (6.282, 0.577, 1.550244),
    (20.493, 0.122, None),
    (7.989, 0.248, 1.730224),  # 5
    (2.653, 0.16, None),
    (6.673, 0.631, 1.948098),
    (-268.586, 0.5, None),
    (-3.338, 0.337, 1.681007),
    (-7.94, 0.041, None),  # 10
    (1.748, 0.9, 1.708654),
    (1.844, 0.638, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.632, None),  # 14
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
