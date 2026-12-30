"""Projection zoom lens with an image inside, 23 elements, 1 to 2.2 mm, f/2 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.05  # no value depends on it

POSITIONS = {  # d20, d28, d30, d33, d38, d41
    1: (6.21, 11.92, 0.11, 2.25, 3.83, 0.11),
    2: (6.25, 5.32, 2.36, 2.13, 2.65, 5.72),
    3: (7.09, 1.15, 2.57, 2.07, 0.11, 11.43),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.899423527, -0.01111208897391, 0.03933859651679, -0.01000546119825, -0.0007595417000069, 0.0007299264707964, -6.08018472031e-05, -2.425955935995e-05, 4.726726282203e-06, 2.810910649902e-07, -1.372613470757e-07, 4.207163289706e-09, 1.944224752209e-09, -1.64517699858e-10, -1.149328423016e-11, 1.825529493094e-12, -8.794541260009e-15, -7.153947833845e-15, 2.708551024032e-16),
    2: (-0.788801956, -0.004157765105297, 0.02088979642499, -0.0003031984217788, -0.002309315712966, 0.0003429606964983, 8.338356826428e-05, -1.795566193318e-05, -2.426192241463e-06, 6.640267147325e-07, 3.573316826676e-08, -1.446185139906e-08, -2.720983714725e-10, 2.141596013514e-10, -3.03013339886e-12, -1.708687156627e-12, 5.833484224811e-14, 6.385909785857e-15, -3.289093024177e-16),
    17: (0.0, -0.004769498260039, 0.01501274429953, -0.006259638610385, -0.0003860396617454, 0.0025905811947, -0.000920767218459, -0.0002790905382281, 0.0002041733918139, 8.194177472307e-06, -2.547135420044e-05, 2.29313404149e-06, 1.774664550482e-06, -3.188473363277e-07, -5.891787171096e-08, 1.66269441161e-08, 3.126009218368e-10, -3.166399763451e-10, 1.855742095512e-11),
    18: (0.0, 0.0003551067070701, 0.004394501513035, 0.00868159719724, -0.008312133417475, 0.002775101304962, 0.001232843296827, -0.001298181901135, 0.0001972070112329, 0.0001779049194122, -7.880426599563e-05, -2.895194746682e-06, 8.255774414307e-06, -1.226392085066e-06, -3.080194853897e-07, 9.586110508611e-08, -6.135577388858e-10, -2.129843830861e-09, 1.890757000932e-10),
}  # fmt: skip


def rows(d20, d28, d30, d33, d38, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-3.0403, 0.999, 1.53158),  # 1
        (-4.6881, 0.8297, None),
        (19.1485, 0.326, 1.60311),
        (3.6304, 0.9924, None),
        (5.6638, 0.2999, 1.58913),  # 5
        (2.7462, 1.6661, None),
        (-13.9172, 2.2203, 1.8044),
        (-9.4825, 2.2698, None),
        (-15.0039, 2.6642, 1.80809),
        (-5.845, 1.2307, None),  # 10
        (11.0738, 2.0761, 1.43875),
        (-4.8838, 0.2442, 1.84666),
        (-6.863, 0.0446, None),
        (31.575, 0.2443, 1.84666),
        (4.7241, 2.6505, 1.497),  # 15
        (-8.8735, 0.7803, None),
        (-5.1336, 1.2212, 1.51007),
        (-4.2456, 3.4224, None),
        (8.3082, 2.1531, 1.755),
        (41.0961, d20, None),  # 20
        (-6.0291, 0.6635, 1.53172),
        (24.8533, 1.1629, None),
        (-21.5, 3.1422, 1.7552),
        (-7.5173, 0.0444, None),
        (8.7946, 1.8919, 1.804),  # 25
        (38.9088, 0.541, None),
        (-81.5191, 0.333, 1.5168),
        (8.8497, d28, None),
        (20.7179, 0.7872, 1.72916),
        (-27.2645, d30, None),  # 30
        (4.7581, 1.4263, 1.7725),
        (-17.1095, 0.2244, 1.62004),
        (3.2579, d33, None),
        (0.0, 0.6659, None),
        (-3.3143, 0.222, 1.85478),  # 35
        (-29.1789, 0.0446, None),
        (-48.9097, 1.0625, 1.53775),
        (-3.7675, d38, None),
        (21.5354, 1.6985, 1.497),
        (-5.1752, 0.2688, 1.60311),  # 40
        (-9.431, d41, None),
        (15.6707, 3.0745, 1.89286),
        (-47.9109, 2.2203, None),
        (0.0, 5.5508, 1.51633),
        (0.0, 0.111, None),  # 45
        (0.0, 0.6661, 1.48749),
        (0.0, 0.037, None),  # 47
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
