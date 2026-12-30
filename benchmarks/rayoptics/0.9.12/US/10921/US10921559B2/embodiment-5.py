"""Miniature camera lens, 5 elements, 4.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.2652, 0.0074481, 0.0023695, -0.0017102, 0.00027989, 0.00010517, -3.9246e-05, -1.0213e-05, 0.0, 0.0),
    3: (0.0, 0.0005219, -0.0070815, 0.0046821, -0.0026817, 0.00028967, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.0085768, -0.052612, 0.059592, -0.051104, 0.023818, -0.0060692, 0.00058357, 0.0, 0.0),
    5: (49.9893, 0.0025316, -0.027855, 0.0071619, 0.0011733, -0.0049855, 0.0022091, -0.00030307, 0.0, 0.0),
    6: (0.0, 0.0071424, -0.017246, 0.00051, 0.0079751, -0.006149, 0.0010345, 0.0, 0.0, 0.0),
    7: (0.0, -0.12877, 0.072443, -0.019044, -0.053987, 0.072132, -0.042531, 0.013307, -0.0021615, 0.00014634),
    8: (0.0, -0.14253, 0.11735, -0.12129, 0.076677, -0.029575, 0.0061109, -0.00051182, 0.0, 0.0),
    9: (-0.0714, 0.027654, -0.003965, 0.00023058, 0.0001677, 2.2817e-05, -6.9303e-06, 0.0, 0.0, 0.0),
    10: (-1.1414, 0.021215, 0.00062763, -6.8766e-05, -1.1805e-05, 8.1047e-07, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.0031837, 0.0018511, -0.00069582, 8.82e-05, -5.0572e-06, 1.0803e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.45, None),  # 1
    (2.6218, 0.6814, 1.85),
    (4.572, 0.5665, None),
    (10.6974, 0.6048, 1.53),
    (20.1878, 0.3747, None),  # 5
    (-125.0, 0.425, 1.53),
    (4.624, 0.1015, None),
    (2.9763, 0.7529, 1.53),
    (-2.3982, 0.74, None),
    (-1.7241, 0.4655, 1.53),  # 10
    (115.2872, 0.0576, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.52, None),  # 13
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
