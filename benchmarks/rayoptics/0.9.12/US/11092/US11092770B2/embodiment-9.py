"""Miniature camera lens, 7 elements, 3.92 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (24.5797, -0.002943, 0.0048731, 0.00047723, -0.00058999, -0.00022151, 9.8701e-05, -2.5728e-05, -2.9503e-06, 7.661e-08),
    2: (20.333, 0.0091415, 0.0048405, 0.0019634, 0.00034552, -0.00060486, -0.0002048, 2.4589e-05, 8.0134e-08, -3.07e-07),
    3: (-1.2128, 0.023866, 0.026617, -0.076912, 0.11783, -0.10113, 0.044653, -0.0081607, 0.0, 0.0),
    4: (-19.9098, -0.091535, 0.037055, 0.0088365, -0.045182, 0.040015, -0.013994, 0.001259, 0.0, 0.0),
    5: (-25.1392, 0.0021009, -0.16894, 0.30628, -0.22977, 0.045764, 0.045449, -0.021601, 0.0, 0.0),
    6: (-7.9992, -0.01236, 0.00057725, -0.0023519, 0.16845, -0.30129, 0.22182, -0.056696, 0.0, 0.0),
    7: (99.0, -0.050795, 0.056281, -0.23927, 0.38641, -0.34509, 0.12645, -0.0064432, 0.0, 0.0),
    8: (5.1445, -0.066719, 0.063627, -0.20063, 0.23674, -0.18255, 0.086373, -0.017758, 0.0, 0.0),
    9: (-4.882, -0.092203, 0.11981, -0.31369, 0.33379, -0.12809, 0.010979, 0.0011917, 0.0, 0.0),
    10: (-2.0571, -0.22546, 0.22083, -0.22668, 0.16217, -0.034753, -0.0097522, 0.0035122, 0.0, 0.0),
    11: (-3.5385, -0.0825, 0.06837, -0.12959, 0.1102, -0.051348, 0.012139, -0.001109, 0.0, 0.0),
    12: (-26.4775, 0.1805, -0.22247, 0.12603, -0.044165, 0.0092725, -0.0010378, 4.7008e-05, 0.0, 0.0),
    13: (-1.7671, -0.35788, 0.16079, -0.042788, 0.008317, -0.0011415, 9.3818e-05, -3.3415e-06, 0.0, 0.0),
    14: (-4.1185, -0.18099, 0.090634, -0.033558, 0.0082617, -0.0012172, 9.5581e-05, -3.0317e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.9871, 0.3, 1.65),  # 1
    (6.4828, 0.0417, None),
    (1.9157, 0.7189, 1.55),
    (5.9267, 0.1389, None),
    (2.6209, 0.23, 1.67),  # 5
    (2.2593, 0.3146, None),
    (12.035, 0.5609, 1.55),
    (-6.7623, 0.2644, None),
    (-1.8124, 0.2475, 1.67),
    (-3.9494, 0.0499, None),  # 10
    (1.7261, 0.5094, 1.55),
    (6.0999, 0.4236, None),
    (1.977, 0.4197, 1.55),
    (1.1331, 0.598, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.2723, None),  # 16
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
