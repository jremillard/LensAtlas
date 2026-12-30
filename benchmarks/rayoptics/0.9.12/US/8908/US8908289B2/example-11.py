"""Miniature camera lens, 5 elements, 3.282 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.79489, 0.0, 0.03101099, 0.0, -0.006302003, 0.0, 0.001141159, 0.0, -0.0002913239, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.99999804, 0.0, 0.006347971, 0.0, 0.01095542, 0.0, -0.005929318, 0.0, 0.0005131714, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.99999685, -0.005840834, -0.03787749, -0.0315242, 0.01682276, 0.01336209, -0.02695738, -0.003507075, 0.01183774, -0.001046062, -0.008788216, 0.0001604902, 0.002493547, 0.001562089, -0.001310308),
    4: (-1.000009, -0.003996626, -0.05814418, -0.02427937, 0.01223894, 0.0150221, 0.004974285, -0.002574151, -0.008133301, -0.005173308, -0.002902555, -1.516162e-05, 0.002303461, 0.002856839, 0.0),
    6: (-0.7262346, 0.0, -0.07906938, 0.0, 0.08210536, 0.0, 0.06698407, 0.0, 0.09698405, 0.0, -0.1605391, 0.0, -0.4029237, 0.0, 0.5211697),
    7: (-0.399991, 0.0, -0.1834744, 0.0, 0.1777867, 0.0, -0.08323675, 0.0, 0.06671458, 0.0, -0.04387563, 0.0, -0.001463579, 0.0, 0.01118453),
    8: (-0.5738361, 0.0, -0.1190222, 0.0, 0.06025195, 0.0, -0.02624234, 0.0, 0.00538309, 0.0, -6.710637e-05, 0.0, -0.0001978684, 0.0, -6.292903e-06),
    9: (-0.8699934, 0.0, -0.007943755, 0.0, -0.0027171, 0.0, 0.003424171, 0.0, -0.00114964, 0.0, -0.0004473483, 0.0, 0.0002197564, 0.0, -3.549348e-05),
    10: (-3.10034, 0.0, -0.1109938, 0.0, 0.01058874, 0.0, 0.002839153, 0.0, -0.0008905495, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.687329, 0.0, -0.09544687, 0.0, 0.02261449, 0.0, -0.003902381, 0.0, 0.0002429436, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.358, 0.5, 1.5319),  # 1
    (-7.7635, 0.2, None),
    (2.2274, 1.01, 1.4714),
    (-4.2269, 0.25, None),
    (0.0, 0.308, None),  # 5
    (-1.9509, 0.529, 1.6317),
    (-5.0196, 0.343, None),
    (1.5483, 0.573, 1.5311),
    (2.9742, 0.5, None),
    (1.2432, 0.495, 1.5311),  # 10
    (1.052, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.417, None),  # 13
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
