"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0, -0.006, -0.0037, -0.012, 0.01197, 0.01356, -0.0351, 0.02669, -0.009, 0.00115),
    2: (-13.101, 0.01484, -0.0546, -0.0452, 0.12694, -0.1111, 0.05601, -0.0175, 0.00311, -0.0002),
    3: (-1.2472, -0.0205, 0.01627, -0.1488, 0.25175, -0.2171, 0.12177, -0.045, 0.00972, -0.0009),
    4: (-7.0515, -0.0205, 0.10486, -0.3805, 0.75149, -0.8792, 0.62566, -0.2656, 0.06174, -0.006),
    5: (8.9156, -0.0324, -0.0045, 0.06384, -0.1003, 0.05665, 0.00724, -0.0234, 0.01032, -0.0015),
    6: (1.66379, -0.0267, -0.1125, 0.59826, -1.3543, 1.7261, -1.3193, 0.59994, -0.1494, 0.01566),
    7: (-4.619, -0.0378, -0.0049, 0.06442, -0.1511, 0.17871, -0.1225, 0.04791, -0.0096, 0.00073),
    8: (5.61159, -0.0667, 0.14302, -0.4869, 0.93128, -1.0571, 0.72412, -0.2938, 0.06506, -0.006),
    9: (-44.124, 0.05707, -0.0758, 0.04539, -0.0145, 0.00087, 5.3e-05, 0.00022, -8e-05, 9.1e-06),
    10: (-4.9813, 0.03529, -0.0999, 0.10243, -0.0647, 0.02598, -0.0068, 0.0011, -0.0001, 4e-06),
    11: (-15.42, 0.09903, -0.1649, 0.14824, -0.1003, 0.04259, -0.0109, 0.00165, -0.0001, 4.7e-06),
    12: (0.17905, -0.0585, 0.05308, -0.0451, 0.01769, -0.0038, 0.00049, -4e-05, 1.5e-06, -3e-08),
    13: (-0.825, -0.303, 0.11661, -0.0228, 0.00114, 0.00047, -0.0001, 1.2e-05, -7e-07, 1.5e-08),
    14: (-1.3872, -0.2937, 0.18771, -0.0863, 0.0269, -0.0055, 0.00073, -6e-05, 2.7e-06, -5e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.367386627, 0.52496, 1.546),  # 1
    (3.194732034, 0.05968, None),
    (3.420339572, 0.567044, 1.546),
    (70.97375214, 0.026546, None),
    (7.778333323, 0.350469, 1.679),  # 5
    (3.816229093, 0.409426, None),
    (5.591688642, 0.369187, 1.546),
    (7.993916661, 0.39653, None),
    (4.100335907, 0.426003, 1.546),
    (5.37283934, 0.303377, None),  # 10
    (4.360928988, 0.424063, 1.679),
    (3.568454408, 0.223456, None),
    (1.78787121, 0.541352, 1.546),
    (1.397505481, 0.200463, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.832254, None),  # 16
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
