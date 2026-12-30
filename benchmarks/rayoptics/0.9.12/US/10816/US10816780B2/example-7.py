"""Fisheye projection lens with an image inside, 23 elements, 8.65 mm, f/2.5001 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.43  # no value depends on it

POSITIONS = {  # d14, d18, d49
    1: (1.9902, 6.2037, 9.23441),
    2: (2.0, 6.1939, 9.25279),
    3: (1.9859, 6.208, 9.22647),
}


def rows(d14, d18, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (64.2901, 3.5, 1.8042),  # 1
        (32.4896, 9.3161, None),
        (52.8994, 2.5, 1.8042),
        (21.3378, 9.2787, None),
        (126.8794, 2.0, 1.77252),  # 5
        (18.5597, 4.6101, None),
        (22.8866, 15.0, 1.54903),
        (-64.8461, 4.1595, None),
        (-66.3651, 15.0, 1.7292),
        (-13.6956, 0.6161, None),  # 10
        (-13.6041, 2.0, 1.83688),
        (284.156, 1.8232, None),
        (984.5148, 8.1489, 1.622),
        (-26.4106, d14, None),
        (93.5351, 9.736, 1.50466),  # 15
        (-53.1082, 19.141, None),
        (-36.2887, 3.0, 1.66034),
        (161.0031, d18, None),
        (-329.5654, 12.5276, 1.8467),
        (-49.8142, 0.2, None),  # 20
        (298.5251, 8.98, 1.8467),
        (-140.2776, 0.2, None),
        (49.6047, 15.0, 1.8467),
        (71.4856, 37.1365, None),
        (-554.1223, 10.4835, 1.68855),  # 25
        (-51.0639, 2.1946, None),
        (-42.223, 2.0, 1.81709),
        (57.8009, 72.17, None),
        (-1426.6231, 8.1882, 1.72592),
        (-82.05, 95.8835, None),  # 30
        (165.9013, 4.7286, 1.84346),
        (-226.1427, 1.221, None),
        (-138.2994, 2.0, 1.59048),
        (2751.3905, 34.9198, None),
        (0.0, 60.5221, None),  # 35
        (165.5221, 2.0, 1.8038),
        (65.2495, 4.3366, None),
        (165.656, 8.7317, 1.55032),
        (-46.7922, 0.6358, None),
        (-49.6669, 2.0, 1.80382),  # 40
        (280.4929, 0.2, None),
        (111.5854, 10.8772, 1.55032),
        (-49.2481, 0.9652, None),
        (-46.2325, 2.5, 1.80573),
        (-77.1529, 0.2, None),  # 45
        (99.3338, 6.9746, 1.72987),
        (-254.9449, 10.0, None),
        (0.0, 95.0, 1.5168),
        (0.0, d49, None),  # 49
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
