"""Miniature camera lens, 4 elements, 5.379 mm, f/2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.19467213, 0.00104397, -0.003854587, -0.005669448, 0.0002890664, 0.000297777, 0.000814432, -0.002370325, 0.0006535388),
    3: (-17.56088, -0.01795894, -0.001358925, -0.02369394, 0.0001627643, 0.002676038, 0.001058748, -0.0005920707, 0.001101738),
    4: (-17.172179, -0.02039733, -0.009370193, -0.02309358, 0.02434239, -0.0242815, -0.01016337, 0.03150103, -0.01080972),
    5: (-12.660851, 0.02154669, -0.06617008, 0.08464524, -0.03886349, -0.01938034, 0.009984676, 0.009769729, -0.004525914),
    6: (8.0954289, 0.01314712, -0.01273391, -0.002097787, 0.0100025, -0.003485799, -0.001724749, 0.001999679, -0.000865649),
    7: (-5.6360455, -0.09713716, 0.007470039, 0.01625708, -0.003021219, -0.0008009991, 0.000468694, 0.0006049526, -9.368671e-05),
    8: (-1.0, -0.06543921, 0.003305732, -0.008892413, 0.002165296, 0.002523263, -0.0003006538, -9.120131e-05, -2.260025e-06),
    9: (-6.4996972, 0.01403482, -0.06509512, 0.03138788, -0.004396672, -0.001308382, 0.0002440012, 0.0001082018, -2.638262e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (3.089, 1.223, 1.51),
    (-7.354, 0.121, None),
    (25.493, 0.517, 1.614),
    (4.605, 1.078, None),  # 5
    (-7.254, 1.1, 1.51),
    (-1.258, 0.12, None),
    (0.0, 0.83, 1.51),
    (1.243, 0.761, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.757, None),  # 11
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
