"""Projection zoom lens with an image inside, 25 elements, 1 to 1.1 mm, f/2.3 to 2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.05  # no value depends on it

POSITIONS = {  # d26, d29, d46
    1: (18.9861, 2.6768, 0.4154),
    2: (17.6674, 3.1313, 1.2796),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.715470539, 0.04103232058342, -0.01103849477548, 0.001189134478501, 0.0008201041890284, -0.0004321430421209, 6.662781235229e-05, 1.163913019091e-05, -5.730839818097e-06, 3.689344651728e-07, 1.549849727228e-07, -2.542844227478e-08, -1.437768872853e-09, 5.390340500583e-10, -9.169259883381e-12, -5.176996585693e-12, 2.6083256897e-13, 1.915673673505e-14, -1.340842597686e-15),
    2: (-5.561189211, 0.04624722891735, -0.01949263368516, 0.004408292506676, -0.0001641482256737, -3.640712293761e-05, -1.537169834223e-05, 4.845205229526e-06, -1.417127353081e-06, 3.594426042431e-07, 3.91431527699e-08, -2.752998567547e-08, 1.166505415409e-09, 6.911059918709e-10, -5.984896409425e-11, -7.915017703911e-12, 8.835925275818e-13, 3.451770298796e-14, -4.468971499394e-15),
    23: (0.0, 4.260815468727e-19, 0.01274116287618, -0.00458484415197, -0.00124148699742, 0.001269017307582, -9.339728181516e-05, -0.0001664525516105, 3.384717668854e-05, 1.212419479423e-05, -3.505103271696e-06, -5.221964882607e-07, 1.943113334365e-07, 1.321005758409e-08, -6.242436899707e-09, -1.794413335956e-10, 1.101017659333e-10, 9.841661571006e-13, -8.284749680532e-13),
    24: (0.0, -1.27394241988e-18, 0.01426401554829, -0.005741208191539, -0.0002511502360391, 0.001100328285847, -0.00026654475632, -8.980126724741e-05, 4.114468925006e-05, 2.887846856126e-06, -2.956004317782e-06, 4.524871929262e-08, 1.190721093864e-07, -6.176135204028e-09, -2.722905941724e-09, 1.69443784624e-10, 3.239379525753e-11, -1.583827328481e-12, -1.496183314918e-13),
}  # fmt: skip


def rows(d26, d29, d46):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-6.3776, 1.1213, 1.53158),  # 1
        (-66.0156, 0.754, None),
        (9.913, 0.3604, 1.7725),
        (4.7233, 1.0153, None),
        (6.9529, 0.2503, 1.84666),  # 5
        (3.7029, 1.0288, None),
        (6.9047, 0.2203, 1.7725),
        (2.8722, 3.2221, None),
        (-4.2714, 1.4054, 1.48749),
        (-17.4782, 0.1412, None),  # 10
        (-9.4135, 1.4689, 1.51742),
        (-6.0983, 0.3843, None),
        (18.1137, 0.6406, 1.80518),
        (-64.7909, 1.7173, None),
        (0.0, 2.1128, 1.7725),  # 15
        (-11.5214, 9.0373, None),
        (8.648, 2.103, 1.497),
        (-8.6478, 0.2603, 1.84666),
        (-144.7073, 0.2703, None),
        (108.9318, 0.2503, 1.84666),  # 20
        (5.6141, 3.3583, 1.59282),
        (-8.6386, 0.1001, None),
        (-10.7269, 0.8009, 1.51633),
        (-11.0126, 5.6053, None),
        (12.3472, 1.6685, 1.84666),  # 25
        (182.4267, d26, None),
        (9.6676, 0.2002, 1.84666),
        (4.4854, 1.5066, 1.8061),
        (-106.2914, d29, None),
        (25.1177, 0.1802, 1.84666),  # 30
        (4.0649, 0.02, None),
        (4.1974, 0.9611, 1.51633),
        (0.0, 1.3951, None),
        (0.0, 0.6581, None),
        (7.5593, 0.6392, 1.80518),  # 35
        (-13.7539, 1.5774, None),
        (-6.163, 0.1802, 1.91082),
        (12.1599, 0.0227, None),
        (14.2825, 1.4015, 1.48749),
        (-3.159, 0.3921, None),  # 40
        (-2.9758, 0.2002, 1.804),
        (9.9854, 0.0206, None),
        (10.8574, 1.2472, 1.497),
        (-4.9723, 0.1191, None),
        (20.2892, 1.6008, 1.497),  # 45
        (-5.1198, d46, None),
        (40.2369, 0.6614, 1.84666),
        (-23.851, 2.5516, None),
        (0.0, 4.6053, 1.51633),
        (0.0, 0.6007, 1.48749),  # 50
        (0.0, 0.0, None),  # 51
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
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
