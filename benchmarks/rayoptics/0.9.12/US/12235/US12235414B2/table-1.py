"""Miniature camera lens, 5 elements, 7.48 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.44124, 0.00078712, 0.0010659, -0.0017764, 0.0015113, -0.00080355, 0.00025787, -4.971e-05, 5.1747e-06, -2.2382e-07),
    2: (9.9895, -0.0047059, 0.0054933, 0.0019582, -0.0040313, 0.002337, -0.00074552, 0.00014033, -1.4638e-05, 6.5627e-07),
    3: (67.961, -0.028894, 0.0071927, 0.019184, -0.022594, 0.013407, -0.0048218, 0.0010734, -0.0001373, 7.8108e-06),
    4: (1.9002, -0.023899, 0.00046936, 0.022251, -0.025625, 0.020919, -0.013728, 0.0067943, -0.0020232, 0.00026005),
    5: (-10.105, 0.11305, -0.2275, 0.28414, -0.3608, 0.37094, -0.26905, 0.12421, -0.032058, 0.0033678),
    6: (-7.2248, 0.26817, -0.46954, 0.68945, -0.87633, 0.85559, -0.57856, 0.24925, -0.060375, 0.0060902),
    7: (34.717, -0.023779, -0.057521, 0.1319, -0.27114, 0.32413, -0.23193, 0.097439, -0.021783, 0.0019825),
    8: (21.003, -0.067146, 0.018537, -0.011793, -0.0051151, 0.015412, -0.012517, 0.0046689, -0.00075009, 3.5791e-05),
    9: (-18.264, -0.17052, 0.20399, -0.13194, 0.079266, -0.046645, 0.019717, -0.0049869, 0.0006714, -3.7256e-05),
    10: (-54.393, -0.098849, 0.085278, -0.0046551, -0.042331, 0.037502, -0.016956, 0.0043984, -0.00061448, 3.5645e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.44, 2.033, 1.5444),  # 1
    (-7.738, 0.13, None),
    (37.893, 0.35, 1.6701),
    (3.333, 1.133, None),
    (1.957, 0.25, 1.5444),  # 5
    (1.394, 1.084, None),
    (22.014, 0.577, 1.6701),
    (-12.462, 0.095, None),
    (-3.492, 0.308, 1.5444),
    (-6.776, 0.276, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.735, None),  # 12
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
