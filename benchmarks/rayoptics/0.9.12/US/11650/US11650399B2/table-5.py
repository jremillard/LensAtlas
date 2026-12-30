"""Miniature camera lens, 7 elements, 3.94 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1025, 0.00221, 0.031379, -0.10027, 0.20497, -0.22741, 0.13348, -0.03271, 0.0, 0.0),
    2: (-99.0, -0.06209, 0.11515, -0.06479, -0.07099, 0.14514, -0.09672, 0.023369, 0.0, 0.0),
    3: (4.3243, -0.13934, 0.14267, -0.04466, -0.12731, 0.22575, -0.15181, 0.040663, 0.0, 0.0),
    4: (5.1502, -0.06903, 0.018105, 0.0401, -0.08966, 0.14093, -0.11165, 0.04676, 0.0, 0.0),
    5: (-99.0, -0.07667, -0.01264, -0.08973, -0.17189, 1.2458, -2.8083, 3.2673, -1.9626, 0.47386),
    6: (98.468, -0.11717, 0.071514, -0.59413, 1.5526, -2.8078, 3.6195, -2.9722, 1.3489, -0.25634),
    7: (18.4472, -0.17405, 0.19017, -0.87945, 2.3583, -4.5264, 6.144, -5.2556, 2.4803, -0.48706),
    8: (-99.0, -0.14195, 0.17698, -0.3774, 0.53731, -0.52119, 0.36575, -0.17952, 0.053777, -0.00703),
    9: (24.2521, -0.07864, 0.18742, -0.25828, 0.21511, -0.11828, 0.046298, -0.01349, 0.002667, -0.00025),
    10: (-2.1721, 0.064125, -0.11156, 0.15962, -0.14171, 0.07545, -0.02171, 0.002573, 9.35e-05, -3.5e-05),
    11: (-64.9719, 0.11662, -0.21898, 0.18564, -0.12168, 0.059462, -0.0222, 0.005987, -0.00097, 6.81e-05),
    12: (99.0, 0.10017, -0.17811, 0.12655, -0.05778, 0.016722, -0.0028, 0.000205, 3.9e-06, -1e-06),
    13: (2.1275, -0.20999, 0.10203, -0.027, 0.008307, -0.00314, 0.000841, -0.00013, 1.08e-05, -3.7e-07),
    14: (-7.4314, -0.13361, 0.078996, -0.03188, 0.009424, -0.002, 0.000287, -2.6e-05, 1.39e-06, -3.2e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7121, 0.6395, 1.55),  # 1
    (7.1856, 0.025, None),
    (5.0, 0.2507, 1.65),
    (3.2633, 0.3915, None),
    (40.7435, 0.3176, 1.55),  # 5
    (-11.7031, 0.1463, None),
    (-6.535, 0.4271, 1.65),
    (463.4353, 0.2607, None),
    (-128.153, 0.6735, 1.55),
    (-1.637, 0.025, None),  # 10
    (-23.0, 0.4798, 1.65),
    (-200.0, 0.3716, None),
    (-18.2972, 0.35, 1.55),
    (1.5091, 0.2274, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4042, None),  # 16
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
