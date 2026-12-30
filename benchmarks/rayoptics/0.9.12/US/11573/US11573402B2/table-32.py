"""Miniature camera lens, 6 elements, 4.57 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-6.1843, 0.17295, -0.12869, 0.13683, -0.081078, -0.047603, 0.15443, -0.1442, 0.063798, -0.011406),
    3: (0.5982, -0.0904, 0.15501, -0.33481, 0.73866, -1.1522, 1.1135, -0.63018, 0.1895, -0.023292),
    4: (77.1962, -0.15526, 0.3, -0.44488, 0.93793, -1.7799, 2.1899, -1.5811, 0.61323, -0.099039),
    5: (3.3642, -0.11177, 0.43311, -1.5163, 5.2117, -12.041, 17.543, -15.461, 7.542, -1.5584),
    6: (88.0473, -0.1014, 0.089959, -0.35478, 0.96267, -1.7493, 1.8566, -1.0014, 0.16098, 0.040108),
    7: (0.0, -0.15331, 0.12366, -0.1371, -0.12921, 0.67553, -1.0912, 0.92312, -0.40258, 0.070747),
    8: (0.0, -0.24127, 0.14287, -0.10349, 0.029564, 0.086735, -0.20756, 0.21628, -0.10434, 0.018499),
    9: (-22.3137, -0.19287, 0.088377, -0.052723, 0.040539, -0.031218, 0.013091, 0.0030186, -0.0039051, 0.00079143),
    10: (0.0, -0.032177, -0.087345, 0.19279, -0.27875, 0.24282, -0.1309, 0.042344, -0.007407, 0.00053351),
    11: (-1.3291, 0.0082943, -0.032695, 0.076535, -0.085966, 0.052259, -0.017855, 0.0034386, -0.00034894, 1.4506e-05),
    12: (-0.5406, -0.28881, 0.26478, -0.15744, 0.062399, -0.01582, 0.0025284, -0.00024691, 1.3476e-05, -3.1537e-07),
    13: (-18.4233, -0.10647, 0.060785, -0.022415, 0.0048125, -0.00052534, 4.9031e-06, 5.3399e-06, -5.3148e-07, 1.6498e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.497, None),  # 1
    (1.652, 0.7341, 1.55),
    (6.9041, 0.105, None),
    (12.6968, 0.23, 1.67),
    (4.0182, 0.3117, None),  # 5
    (16.0189, 0.4717, 1.55),
    (27.7368, 0.1606, None),
    (13.4664, 0.2622, 1.67),
    (14.343, 0.3831, None),
    (-67.9087, 0.4995, 1.55),  # 10
    (-2.352, 0.6287, None),
    (-5.5944, 0.4699, 1.54),
    (2.0028, 0.5617, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2157, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
