"""Miniature camera lens, 7 elements, 4.082 mm, f/1.783. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.02608948, -0.01180297, 0.05912673, -0.2071003, 0.3636707, -0.3777332, 0.2151853, -0.06296787, 0.006237525),
    2: (-13.75731, -0.09343538, 0.2260252, -0.4775557, 0.6909691, -0.6905273, 0.4477653, -0.1716854, 0.029121342),
    3: (-9.000159, -0.09888735, 0.174393, -0.1996546, 0.01708685, 0.4211534, -0.6028402, 0.3493936, -0.075071581),
    4: (-2.00001, -0.0570076, 0.1237706, -0.6757765, 2.675257, -5.848008, 7.36161, -4.903291, 1.340907716),
    5: (5.396759, -0.03703712, -0.1095054, 0.7407411, -3.028763, 6.925041, -8.596335, 5.589189, -1.486573473),
    6: (-3.142758, -0.01300489, -0.1740201, 0.8812542, -2.662834, 4.85562, -4.905205, 2.619759, -0.573681312),
    7: (-53.4496, -0.0790102, -0.01377806, -0.1353535, 0.2618856, 0.03247314, -0.4629144, 0.5187094, -0.198234726),
    8: (16.47567, -0.03718506, 0.08145438, -0.5832553, 1.339305, -1.71349, 1.31573, -0.5547641, 0.09784194),
    9: (-1.886335, -0.02388695, 0.1411841, -0.6424439, 1.297897, -1.591851, 1.155108, -0.4590689, 0.076726075),
    10: (29.13499, -0.123259, 0.05420246, -0.01999485, 0.09631672, -0.1771018, 0.1350382, -0.04638649, 0.005981131),
    11: (-49.99995, 0.01354135, -0.2672998, 0.3866085, -0.3512278, 0.2004651, -0.07280221, 0.01569418, -0.00149903),
    12: (-34.58415, -0.04778113, -0.01890693, 0.03147563, -0.01950289, 0.006210579, -0.001066927, 9.178985e-05, -2.891e-06),
    13: (-0.9218118, -0.4237182, 0.2552317, -0.09521465, 0.02287394, -0.003474639, 0.0003198017, -1.6209e-05, 3.47e-07),
    14: (-0.9276724, -0.2710924, 0.1458954, -0.05822372, 0.01574548, -0.00275163, 0.0002944932, -1.744426e-05, 4.36e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6328, 0.5929, 1.544),  # 1
    (6.1955, 0.02, None),
    (2.7914, 0.1662, 1.661),
    (2.0053, 0.2253, None),
    (3.8029, 0.2659, 1.544),  # 5
    (7.426, 0.2888, None),
    (-10.6351, 0.3235, 1.544),
    (-5.5393, 0.2158, None),
    (-3.1872, 0.23, 1.65),
    (-8.3961, 0.1676, None),  # 10
    (3.694, 0.7181, 1.65),
    (3.3058, 0.1, None),
    (1.8894, 0.6334, 1.534),
    (1.5902, 0.1712, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5517, None),  # 16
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
