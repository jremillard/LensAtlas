"""Wide-angle lens, 7 elements, 3.28 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.7418, 0.10521, -0.056632, 0.029023, -0.01145, 0.0031589, -0.00057535, 6.4768e-05, -3.9627e-06, 9.4255e-08),
    2: (-4.1869, 0.14383, -0.089592, 0.058359, -0.031269, 0.007894, 9.6932e-05, -0.00048617, 9.6438e-05, -6.1767e-06),
    3: (0.4627, 0.0035226, -0.09572, 0.16281, -0.35546, 0.47354, -0.37592, 0.18948, -0.057029, 0.0077138),
    4: (2.3775, 0.024223, -0.20544, 1.4971, -7.4736, 22.722, -42.254, 47.332, -29.322, 7.7502),
    6: (99.0, -0.009323, -0.078966, 0.28332, -0.48775, -0.84198, 5.1283, -9.0389, 7.229, -2.2137),
    7: (0.0629, -0.045082, -0.012113, 0.2979, -1.1383, 2.3325, -2.9412, 2.2475, -0.95383, 0.17215),
    8: (9.5873, -0.10472, 0.049898, 0.0036349, -0.064775, 0.089566, -0.070338, 0.034332, -0.009752, 0.0012307),
    9: (-0.037, -0.060125, -0.00018639, 0.040688, -0.052734, 0.038088, -0.01718, 0.0047798, -0.00075178, 5.1121e-05),
    10: (-0.5173, 0.017611, -0.043735, 0.10037, -0.15501, 0.15774, -0.11101, 0.056207, -0.02055, 0.0052778),
    11: (0.011, -0.20543, -0.0082628, 0.13305, -0.1889, 0.16598, -0.099652, 0.041552, -0.011942, 0.0023127),
    12: (-1.0032, -0.12543, 0.071535, -0.035472, 0.013327, -0.0037824, 0.00079215, -0.00011903, 1.2497e-05, -8.8793e-07),
    13: (-1.0107, 0.18215, -0.064644, 0.012716, 0.00060578, -0.0012392, 0.00038892, -6.7433e-05, 7.3634e-06, -5.1822e-07),
    14: (-1.0195, -0.03245, -0.072866, 0.045996, -0.013852, 0.0025343, -0.00029445, 2.0324e-05, -5.2354e-07, -3.7214e-08),
    15: (-0.9972, -0.2228, 0.086236, -0.029353, 0.0081264, -0.0016859, 0.00025087, -2.6276e-05, 1.9089e-06, -9.3837e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.8012, 0.4595, 1.54),  # 1
    (7.6367, 0.5924, None),
    (2.9654, 0.3407, 1.57),
    (4.0061, 0.2643, None),
    (0.0, 0.0311, None),  # 5
    (-80.0, 0.9809, 1.54),
    (-1.7527, 0.1453, None),
    (11.4408, 0.373, 1.67),
    (3.7789, 0.5729, None),
    (-4.6241, 0.6133, 1.54),  # 10
    (2.6718, 0.035, None),
    (1.6273, 1.115, 1.55),
    (-1.898, 0.2905, None),
    (2.3573, 0.5791, 1.65),
    (1.0576, 0.6397, None),  # 15
    (0.0, 0.21, 1.51),
    (0.0, 0.6814, None),  # 17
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
