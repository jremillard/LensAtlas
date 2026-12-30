"""Miniature camera lens, 7 elements, 6.572 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.086659, 0.0014929, 0.00048522, 0.0016772, -0.0038131, 0.0041683, -0.0025701, 0.00090245, -0.00016856, 1.2495e-05),
    2: (-17.343, -0.0036685, -0.00020938, -0.00017079, 0.0002633, -0.0003858, 0.0002823, -0.00013365, 3.318e-05, -3.3293e-06),
    3: (36.08, -0.010905, 0.006838, 0.00054264, 0.00041195, -0.0022703, 0.0021147, -0.00092751, 0.00020683, -1.8319e-05),
    4: (12.664, -0.0035331, 0.016621, -0.023716, 0.044958, -0.051554, 0.035874, -0.014741, 0.0032897, -0.0003016),
    5: (-77.475, -0.013971, -0.00021245, -0.0014644, -0.0098194, 0.015935, -0.012789, 0.0056381, -0.0013151, 0.00012647),
    6: (-61.122, -0.027058, 0.013051, -0.020563, 0.016281, -0.0097855, 0.0038177, -0.0008606, 0.00010402, -6.0645e-06),
    7: (23.225, -0.061947, 0.040499, -0.062501, 0.06845, -0.04857, 0.021448, -0.0055578, 0.00077107, -4.4326e-05),
    8: (4.6773, -0.051598, 0.024786, -0.031054, 0.027726, -0.015918, 0.0057234, -0.0012009, 0.00013334, -6.056e-06),
    9: (-35.217, -0.003289, -0.0097874, 0.0044057, -0.00098058, -0.00045986, 0.0002729, -5.1319e-05, 4.2606e-06, -1.345e-07),
    10: (-40.218, -0.029467, 0.0029959, -0.00052442, 0.0017575, -0.0013581, 0.00043358, -6.8364e-05, 5.3173e-06, -1.6371e-07),
    11: (-13.508, 0.04278, -0.062284, 0.026955, -0.0063502, 0.00080579, -4.6224e-05, -1.5934e-07, 1.3941e-07, -4.5219e-09),
    12: (2.6731, 0.05185, -0.066958, 0.028576, -0.0070244, 0.001067, -0.00010121, 5.8297e-06, -1.863e-07, 2.5322e-09),
    13: (-0.36496, -0.031807, 0.0061701, 5.7057e-05, -0.00011755, 1.4932e-05, -9.4003e-07, 3.3349e-08, -6.3928e-10, 5.1754e-12),
    14: (-0.29751, -0.053333, 0.013814, -0.0023318, 0.00024806, -1.6924e-05, 7.3794e-07, -1.9877e-08, 3.0171e-10, -1.981e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.374, 0.876, 1.5444),  # 1
    (7.633, 0.234, None),
    (132.639, 0.371, 1.67),
    (8.709, 0.364, None),
    (12.794, 0.454, 1.5346),  # 5
    (28.498, 0.271, None),
    (11.061, 0.318, 1.661),
    (12.36, 0.727, None),
    (-50.596, 0.661, 1.5346),
    (-5.198, 0.54, None),  # 10
    (5.669, 0.321, 1.5661),
    (8.011, 0.684, None),
    (-4.616, 0.622, 1.5444),
    (4.831, 0.2, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.627, None),  # 16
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
