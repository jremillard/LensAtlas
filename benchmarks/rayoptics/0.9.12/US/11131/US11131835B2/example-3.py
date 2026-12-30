"""Miniature camera lens, 5 elements, 3.94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.4736398, 0.003139409, 0.1185715, -0.3669964, 0.7294864, -0.8387147, 0.523412, -0.1396, 0.0, 0.0),
    3: (0.0, -0.1520894, 0.4763667, -1.319504, 2.495123, -2.772797, 1.597178, -0.3745647, 0.0, 0.0),
    4: (4.490399, -0.2479466, 0.9185524, -2.076525, 3.7079, -4.255825, 2.654877, -0.6769271, 0.0, 0.0),
    5: (-7.594533, -0.1009827, 0.3291764, 0.5606815, -3.023702, 5.886168, -5.57138, 2.193319, 0.0, 0.0),
    6: (0.0, -0.199864, -0.04510297, -0.08087428, 2.498081, -13.39239, 35.35904, -51.21699, 38.94939, -12.25001),
    7: (0.0, -0.1619674, 0.162379, -0.9950482, 3.295423, -6.567917, 8.168819, -6.225716, 2.695539, -0.5098844),
    8: (0.0, 0.003129797, -0.04090294, -0.1392205, 0.3944472, -0.5001498, 0.3520806, -0.1381154, 0.02829786, -0.002370447),
    9: (-3.974508, -0.01199651, -0.08588449, 0.08571423, -0.02278392, -0.003252351, 0.003755366, -0.001411662, 0.0003249048, -3.288952e-05),
    10: (-0.8379126, -0.1277279, -0.007635982, 0.09509768, -0.06191041, 0.01876813, -0.002857193, 0.0001523405, 1.06294e-05, -1.234773e-06),
    11: (-8.658319, -0.1308176, 0.08319776, -0.04158989, 0.01489375, -0.003758137, 0.0006468312, -7.286912e-05, 4.951601e-06, -1.562603e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4641, None),  # 1
    (1.3958, 0.69, 1.544),
    (5.3821, 0.1204, None),
    (13.2526, 0.205, 1.671),
    (3.4045, 0.2908, None),  # 5
    (8.7789, 0.31, 1.661),
    (15.3198, 0.548, None),
    (-7.2178, 0.6337, 1.544),
    (-1.0795, 0.1527, None),
    (-5.0543, 0.4559, 1.535),  # 10
    (1.2831, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.6388, None),  # 13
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
