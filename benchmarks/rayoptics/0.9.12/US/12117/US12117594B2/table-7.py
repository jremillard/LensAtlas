"""Miniature camera lens, 7 elements, 6.49 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.2, 0.0128, -0.00294, 0.00401, -0.00357, 0.002, -0.000685, 0.000139, -1.51e-05, 6.71e-07),
    2: (29.8, -0.00907, 0.00555, 0.000856, -0.00387, 0.00323, -0.00146, 0.000381, -5.41e-05, 3.22e-06),
    3: (-25.5, -0.0328, 0.0209, -0.00883, 0.00237, 6.34e-05, -0.000554, 0.000296, -6.77e-05, 5.88e-06),
    4: (-7.9, -0.0245, 0.0146, 0.00139, -0.0109, 0.011, -0.00629, 0.00219, -0.000428, 3.67e-05),
    5: (64.6, -0.021, 0.0132, -0.0279, 0.0355, -0.0293, 0.0153, -0.00485, 0.000848, -6.13e-05),
    6: (97.7, -0.0402, 0.0225, -0.032, 0.0266, -0.0127, 0.0037, -0.000671, 7.13e-05, -3.33e-06),
    7: (61.3, -0.0482, 0.0275, -0.0416, 0.0326, -0.0131, 0.00295, -0.000398, 3.32e-05, -1.46e-06),
    8: (-98.0, -0.0267, 0.0188, -0.0246, 0.015, -0.00486, 0.000901, -9.71e-05, 5.75e-06, -1.41e-07),
    9: (7.97, -0.0121, 0.0387, -0.0301, 0.0111, -0.0024, 0.000327, -2.93e-05, 1.71e-06, -5.04e-08),
    10: (-0.683, -0.0176, 0.0267, -0.016, 0.00487, -0.000909, 0.000116, -1.02e-05, 5.32e-07, -1.22e-08),
    11: (-23.0, 0.0434, -0.0228, 0.00476, -0.000782, 0.000138, -2.12e-05, 2.06e-06, -1.05e-07, 2.1e-09),
    12: (8.34, 0.0605, -0.0304, 0.00715, -0.0011, 0.000114, -7.96e-06, 3.6e-07, -9.49e-09, 1.12e-10),
    13: (-67.0, -0.0378, 0.00573, -0.000943, 0.000184, -2.38e-05, 1.82e-06, -8.05e-08, 1.93e-09, -1.94e-11),
    14: (-5.91, -0.0263, 0.00516, -0.000923, 0.000121, -1.04e-05, 5.69e-07, -1.94e-08, 3.8e-10, -3.27e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2537, 0.945, 1.55),  # 1
    (29.9565, 0.3, None),
    (5.5932, 0.315, 1.67),
    (3.3282, 0.5014, None),
    (19.4152, 0.9479, 1.54),  # 5
    (-23.0859, 0.2991, None),
    (-17.4926, 0.5625, 1.67),
    (-17.265, 0.4964, None),
    (-9.0043, 0.6813, 1.55),
    (-4.5526, 0.1, None),  # 10
    (5.8886, 0.6639, 1.54),
    (11.6039, 0.7944, None),
    (5.5543, 0.6, 1.54),
    (1.8436, 0.5256, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5313, None),  # 16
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
