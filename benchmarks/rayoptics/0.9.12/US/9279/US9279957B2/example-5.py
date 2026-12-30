"""Miniature camera lens, 5 elements, 5.383 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    2: (-21.389432, -0.10267663, 17.897563, -151.58801, 662.86415, -1697.675, 2419.4257, -1222.3569, -1382.8394, 1826.0521, 1072.3277, -3305.3621, 2342.3952, -581.11471),
    3: (-24.463409, -0.3904121, 4.0052266, -21.148635, 62.289021, -94.538981, 25.529698, 133.16391, -141.92396, -113.47952, 321.41734, -239.39069, 66.971227, -2.6703722),
    4: (-17.964387, -0.22175122, 3.3423785, -17.454682, 50.919604, -89.729985, 122.8524, -228.75514, 455.05375, -536.79205, 212.0909, 190.53377, -232.37645, 70.636574),
    5: (-2.000009, 0.56854527, -3.4226924, 10.40256, -11.133571, 21.500607, -227.10694, 911.07123, -1828.5964, 2058.1302, -1257.9251, 309.14362, 47.146969, -29.547676),
    6: (-26.208594, 0.078860175, 0.47868189, -7.5572534, 20.822296, -26.658282, 28.305679, -47.548393, 59.054836, -18.828966, -35.248371, 42.435823, -18.290064, 2.846694),
    7: (-10.6721497, 0.34790043, -0.98298115, -0.2586064, 4.6994403, -12.069102, 16.30311, -6.7045527, -10.690993, 14.06513, -2.5050978, -4.9360364, 3.3044009, -0.64158617),
    8: (-2.000009, 1.5584533, -5.1194578, 8.3678644, -5.1432685, -7.3674345, 15.7422, -7.0947737, -6.27432, 7.3922937, -0.92086714, -1.9938065, 1.0908279, -0.17764775),
    9: (7.38e-05, 2.718908, -10.777028, 23.377037, -31.810995, 25.731143, -9.6217351, -1.8332456, 3.712749, -1.8038088, 0.55403288, -0.17220626, 0.04774796, -0.0061655701),
    10: (-7.093909, 1.7935727, -7.1108136, 11.171314, -7.9572204, 0.45223696, 3.4692255, -2.7055463, 1.0735499, -0.33573962, 0.11700521, -0.034085774, 0.005385431, -0.00030259102),
    11: (-5.470175, 0.33246433, -1.6285435, 2.2207558, -1.1847462, -0.096421125, 0.41762268, -0.14875831, -0.035185903, 0.035722896, -0.0046193567, -0.0026225916, 0.00095957509, -9.4718795e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.051, None),  # 1
    (1.49515, 0.528, 1.52999),
    (60.77184, 0.199, None),
    (-4.84638, 0.357, 1.62053),
    (-43.29513, 0.699, None),  # 5
    (-2.99319, 0.434, 1.59391),
    (-6.53278, 0.507, None),
    (50.46015, 0.408, 1.634),
    (-7.51004, 0.408, None),
    (593.76473, 0.923, 1.53001),  # 10
    (2.08206, 0.49, None),
    (0.0, 0.21, 1.51633),
    (0.0, 0.26, None),  # 13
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
