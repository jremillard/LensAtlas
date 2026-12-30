"""Miniature camera lens, 8 elements, 9.4 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0423, 0.00050232, -0.0012366, 0.0016329, -0.0012109, 0.00053394, -0.00013848, 1.907e-05, -9.4684e-07, -3.0117e-08),
    2: (5.7434, -0.01048, 0.014196, -0.012508, 0.0086658, -0.0043036, 0.0015136, -0.00036232, 5.2694e-05, -3.4524e-06),
    3: (17.2753, -0.0062436, 0.015157, -0.012606, 0.0079349, -0.0035459, 0.0011691, -0.00028472, 4.5026e-05, -3.252e-06),
    4: (3.532, 0.0011326, 0.0091954, -0.0098203, 0.010644, -0.0080296, 0.0042278, -0.0013799, 0.00024369, -1.7492e-05),
    5: (18.7125, -0.010125, 0.0036623, 0.00053223, -0.00012835, 5.4017e-05, 0.00022334, -0.00014326, 2.9338e-05, -1.9416e-06),
    6: (22.7351, -0.010597, 0.0037202, -0.0029239, 0.0043183, -0.0031949, 0.001548, -0.00045211, 7.1615e-05, -4.6773e-06),
    7: (50.0, -0.013497, -0.012035, 0.0097001, -0.0085117, 0.0057832, -0.0027083, 0.0008546, -0.00016174, 1.338e-05),
    8: (50.0, -0.01938, -0.0022559, -0.0021222, -0.00015657, 0.0013353, -0.00067107, 0.00015713, -2.1031e-05, 1.2475e-06),
    9: (50.0, -0.031974, 0.0094758, -0.0032463, -0.0033997, 0.0042521, -0.002005, 0.00049425, -6.4756e-05, 3.5656e-06),
    10: (-99.0, -0.030671, 0.010253, -0.0062313, 0.0030591, -0.0011751, 0.00033146, -6.5282e-05, 7.7321e-06, -3.9001e-07),
    11: (-39.2602, -0.030881, 0.0024296, 0.0012885, -0.0016162, 0.000671, -0.00015067, 1.9689e-05, -1.4473e-06, 4.878e-08),
    12: (-99.0, -0.029877, 0.0032587, 0.0011662, -0.0010344, 0.00034167, -5.8766e-05, 5.607e-06, -2.8375e-07, 5.9857e-09),
    13: (1.5189, -0.003533, -0.013695, 0.0047592, -0.0010436, 0.00015083, -1.3626e-05, 7.3807e-07, -2.2018e-08, 2.793e-10),
    14: (23.1632, 0.014964, -0.01704, 0.0052323, -0.0010439, 0.00014028, -1.2165e-05, 6.4471e-07, -1.8901e-08, 2.3425e-10),
    15: (-1.1712, -0.00085902, -0.0016133, 0.00052294, -6.4517e-05, 4.4842e-06, -1.938e-07, 5.2184e-09, -8.0643e-11, 5.4728e-13),
    16: (40.5271, -0.013049, 0.0011876, -4.933e-05, -3.1014e-07, 4.75e-08, 5.5739e-09, -5.1119e-10, 1.4869e-11, -1.5062e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6366, 1.0138, 1.55),  # 1
    (9.7619, 0.05, None),
    (11.2552, 0.33, 1.68),
    (5.1534, 0.2333, None),
    (8.3525, 0.4052, 1.55),  # 5
    (8.8894, 0.5186, None),
    (-87.759, 0.33, 1.57),
    (-318.1162, 0.0916, None),
    (-234.0358, 0.4026, 1.68),
    (-83.5585, 0.8976, None),  # 10
    (27.5068, 0.4108, 1.57),
    (126.5824, 0.8766, None),
    (7.7252, 0.4, 1.55),
    (21.3889, 1.1225, None),
    (-4.012, 0.5, 1.54),  # 15
    (49.6883, 0.5652, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9482, None),  # 18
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
