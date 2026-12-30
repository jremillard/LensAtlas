"""Miniature camera lens, 6 elements, 1.31 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.029435396, -0.0014177565, -0.0010271427, -0.00019574916, -1.4033216e-05, 4.3022442e-06, 2.2548755e-06, 6.7730233e-07, 1.3681069e-07, 1.0802148e-08, -7.3223196e-09, -3.9428358e-09, -1.2191358e-09, -1.8518535e-10, 2.8000483e-11, 4.3070595e-11, 6.6725349e-12, -2.6882543e-12),
    4: (-1.0, 0.06323788, -0.020998794, 0.013045598, 0.00613067, -0.00016516443, -0.00094895306, -0.00047216004, -0.0001512345, -2.3243903e-05, 1.0008595e-05, 1.1485179e-05, 6.3733967e-06, 2.2240061e-06, 2.6515664e-07, -3.3488685e-07, -3.062774e-07, -1.1644221e-07, 6.9038745e-08),
    5: (-1.0, 0.0011524321, 0.012825813, 0.0015024288, 0.0011291876, 0.00044383361, -0.00025270545, -0.00022637358, -4.014489e-05, 3.4685321e-05, 2.4636511e-05, 6.8697121e-06, -1.1088391e-06, -2.2864177e-06, -1.2852731e-06, -1.8694037e-07, 2.048022e-07, 2.0068691e-07, -6.5659299e-08),
    6: (-1.0, -0.0024666675, 0.028157943, -0.013113929, -0.0049130077, 0.021988229, 0.01448864, -0.0099426912, -0.022992864, -0.014135637, 0.01946362, -0.013722125, 0.085745911, -0.07552207, -0.03635972, 0.11760476, -0.11114909, 0.042269099, -0.0020315415),
    10: (0.0, -0.0056487593, -0.01544911, -1.3697411e-05, -2.5443167e-05, -0.00023666339, -3.8604781e-05, 9.1489687e-05, 8.5241718e-05, 2.5745442e-05, -2.7635685e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.014999331, -0.0086372961, -0.0021505026, -6.1354508e-05, 0.00013235293, 5.7819817e-05, 1.2395774e-05, 6.3328409e-07, -1.1241963e-06, -2.8380372e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, -0.0030707778, -0.0063073038, 0.00073331087, 0.00031518354, 4.7399959e-05, 5.3470188e-06, 2.8448009e-06, 1.8194423e-06, 6.3883485e-07, 5.5540427e-08, -1.244435e-07, -8.8088469e-08, -3.3302139e-08, -4.0048431e-09, 5.8736764e-09, 3.3824856e-09, -3.0079628e-10, -2.6066932e-10),
    13: (-1.0, -0.0056048503, 0.016289539, -0.0025669546, -0.00075138339, 0.00010700628, 0.00012647514, 4.0657515e-05, 6.8548781e-06, -1.6399011e-06, -1.4808007e-06, -5.4159082e-07, -5.656906e-08, 6.8961522e-08, 5.973263e-08, -2.3215205e-08, 9.906876e-09, -5.844357e-09, 9.5513453e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.072, 1.1, 1.7725),  # 1
    (4.8454, 2.76434, None),
    (-11.5218, 1.10069, 1.5339),
    (1.9329, 1.39107, None),
    (3.5446, 3.13824, 1.6336),  # 5
    (9.0612, 0.37228, None),
    (0.0, 0.3002, None),
    (5.9129, 2.61003, 1.618),
    (-3.0024, 0.2, None),
    (-14.9178, 0.8, 1.6336),  # 10
    (3.4594, 0.15, None),
    (3.9457, 2.66775, 1.5339),
    (-2.248, 1.45, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.9816, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
