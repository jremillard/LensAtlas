"""Miniature camera lens, 7 elements, 3.25 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-6.87069, 0.1265256539, -0.131722827, 0.01709398508, 0.1358767835, -0.3686222288, 0.3284438808, -0.1076279318, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -0.1639399274, -0.1383518564, 1.007390338, -2.987432237, 5.490154256, -6.245645784, 3.950235461, -1.061438821, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-78.7737, -0.119003673, 0.03038847616, 0.6969771291, -1.397975605, 1.325231035, -0.5143768857, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-12.9956, 0.01335030308, -0.02315261595, 0.6085175198, -1.309702942, 1.283491062, -0.4501591097, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (25.4981, -0.0514110735, -0.2299968224, 1.018152089, -4.18213648, 10.05819776, -14.0933544, 10.51856344, -3.106307818, -0.0004228118999, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -0.04775062, -0.1387027799, 0.414164892, -1.065905153, 1.561581636, -1.402868022, 0.7324988864, -0.1567870067, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-48.678, -0.05326957716, -0.1760956829, 0.1036840433, 0.5879288373, -1.310762178, 1.153506306, -0.4639935955, 0.07052582687, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-29.5247, 0.09470619318, -0.502599784, 0.6320345642, -0.6337838052, 0.6360941589, -0.5246708026, 0.2775386113, -0.07705158928, 0.00854229756, -0.0001660215506, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.3179874122, -0.5748190665, 0.8741526712, -1.51548392, 2.16514661, -2.264925831, 1.671546554, -0.8355710853, 0.2661174172, -0.04828098109, 0.003768976724, 0.0, 0.0, 0.0),
    12: (0.0, -0.2573375186, -0.2285872671, 1.880054707, -4.443946864, 6.385077043, -6.263717601, 4.301228913, -2.051596502, 0.6620642557, -0.1373571711, 0.01649614619, -0.0008703462869, 0.0, 0.0),
    13: (-1.06148, -0.1855417876, 0.03055313304, 0.181465088, -0.7011817612, 0.8543178497, -0.4069838329, -0.04963036686, 0.1526232944, -0.07735239546, 0.0192655222, -0.002457133827, 0.0001283040624, 0.0, 0.0),
    14: (-20.6457, 0.2894516921, -0.1245844252, -0.5192781272, 0.8409979469, -0.6452237257, 0.3001714156, -0.08929478895, 0.01693595002, -0.001960477954, 0.000124606446, -3.285987068e-06, 0.0, 0.0, 0.0),
    16: (-9.00562, -0.3745831736, -0.3675924823, 1.744799755, -2.869528247, 2.837977431, -1.867826475, 0.8577059056, -0.2818108574, 0.06686663048, -0.01139274582, 0.001361584342, -0.000108497581, 5.181475089e-06, -1.122557605e-07),
    17: (-2.64593, -0.6136327787, 0.8293066139, -0.8104478463, 0.570148231, -0.2909898462, 0.1101644168, -0.0314229352, 0.006778772607, -0.001097347045, 0.0001307193351, -1.107265148e-05, 6.287560048e-07, -2.138477753e-08, 3.282802135e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.186, None),  # 1
    (1.7683, 0.543, 1.545),
    (8.3383, 0.088, None),
    (7.1451, 0.18, 1.686),
    (3.3539, 0.161, None),  # 5
    (0.0, 0.035, None),
    (6.0159, 0.378, 1.544),
    (10.7305, 0.205, None),
    (4.5693, 0.242, 1.544),
    (4.6741, 0.146, None),  # 10
    (-19.7022, 0.378, 1.544),
    (7.5136, 0.03, None),
    (1.1647, 0.371, 1.544),
    (3.245, -0.154, None),
    (0.0, 0.56, None),  # 15
    (1.1466, 0.283, 1.534),
    (0.7188, 0.38, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.342, None),  # 19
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[15]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
print(json.dumps(out))
