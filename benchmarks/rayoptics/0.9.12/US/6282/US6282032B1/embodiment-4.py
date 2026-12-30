"""Zoom lens, 31 elements, 1 to 18.5 mm, f/1.54 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 37
EPD = 0.05  # no value depends on it

POSITIONS = {  # d17, d26, d36, d56
    1: (0.72, 20.79, 0.3, 1.537519),
    2: (10.45, 8.86, 2.51, 1.540336),
    3: (14.65, 0.73, 6.44, 1.536052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.0, 1.157e-05, -1.003e-06, 2.183e-08),
    28: (0.0, 8.805e-05, 5.928e-06, -3.655e-07, 7.795e-09),
    35: (0.0, 0.0, -6.772e-07, -2.508e-10, 0.0),
}  # fmt: skip


def rows(d17, d26, d36, d56):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (45.8264, 0.6528, 1.77621),  # 1
        (12.6882, 5.2005, None),
        (-23.6007, 0.625, 1.77621),
        (-188.0964, 0.0208, None),
        (31.2041, 1.4504, 1.72311),  # 5
        (87.3082, 1.2989, None),
        (-164.9179, 2.014, 1.49845),
        (-21.9184, 0.0278, None),
        (-328.2393, 0.6111, 1.81265),
        (32.4918, 1.9938, 1.49845),  # 10
        (-49.6788, 4.6873, None),
        (122.4153, 2.5195, 1.49845),
        (-23.5407, 0.0208, None),
        (27.5327, 1.8824, 1.49845),
        (-342.7973, 0.0208, None),  # 15
        (16.2862, 1.1834, 1.62286),
        (25.6486, d17, None),
        (11.2637, 0.2083, 1.88815),
        (6.0165, 0.8647, None),
        (-59.2052, 0.2083, 1.77621),  # 20
        (15.1451, 0.8782, None),
        (-7.1449, 0.2083, 1.77621),
        (-130.1985, 1.1332, 1.81643),
        (-5.7246, 0.1212, None),
        (-5.1946, 0.2083, 1.82017),  # 25
        (-27.5533, d26, None),
        (111.1111, 0.8814, 1.50014),
        (-15.6333, 0.0278, None),
        (43.0926, 0.3472, 1.65223),
        (11.9784, 1.4619, 1.59143),  # 30
        (-20.8564, 0.0278, None),
        (29.0349, 1.2777, 1.60548),
        (-13.4066, 0.3472, 1.85501),
        (-29.5167, 0.0278, None),
        (19.7407, 1.0348, 1.48915),  # 35
        (-25.4667, d36, None),
        (0.0, 0.7442, None),
        (-6.3287, 0.2083, 1.73234),
        (5.3739, 0.6603, 1.85504),
        (10.1827, 0.8639, None),  # 40
        (-4.5526, 0.25, 1.75844),
        (-67.1883, 1.1601, 1.73429),
        (-4.3603, 3.125, None),
        (-147.8366, 0.25, 1.75844),
        (4.6357, 1.5711, 1.55098),  # 45
        (-7.3254, 0.0278, None),
        (13.3219, 0.25, 1.83932),
        (4.5049, 1.1166, 1.48915),
        (-33.144, 0.0278, None),
        (21.4663, 1.1406, 1.49845),  # 50
        (-5.0192, 0.25, 1.81264),
        (-32.5034, 0.0694, None),
        (12.0186, 1.2148, 1.48915),
        (-5.5637, 0.6944, None),
        (0.0, 6.9444, 1.51825),  # 55
        (0.0, d56, None),  # 56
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
