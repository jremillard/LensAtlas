"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it
DISTANCE = 51.0  # of the object

POSITIONS = {  # d5, d11, d19, d26, d37, d41
    1: (32.142, 58.194, 3.0, 3.34, 23.777, 0.003824083),
    2: (28.009, 27.683, 39.963, 5.44, 19.357, 0.00501207),
    3: (24.962, 8.473, 64.634, 7.048, 15.336, 0.00548923),
}


def rows(d5, d11, d19, d26, d37, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 9.26, 1.51825),  # 1
        (0.0, 2.74, None),
        (0.0, 35.0, None),
        (0.0, 60.0, 1.51825),
        (0.0, d5, None),  # 5
        (206.3131, 6.508, 1.48915),
        (-156.0897, 15.114, None),
        (130.1657, 8.0, 1.61639),
        (61.383, 1.693, None),
        (80.872, 12.0, 1.43985),  # 10
        (232.898, d11, None),
        (672.762, 6.836, 1.61639),
        (82.8549, 2.818, None),
        (110.5678, 9.282, 1.43985),
        (-65.4332, 0.3, None),  # 15
        (-67.0268, 6.107, 1.61639),
        (-156.9702, 50.171, None),
        (160.2358, 10.874, 1.43985),
        (-98.7058, d19, None),
        (37.4259, 5.034, 1.69417),  # 20
        (212.9113, 0.3, None),
        (22.9775, 8.363, 1.72538),
        (18.2286, 1.827, None),
        (101.2051, 2.247, 1.72538),
        (17.6992, 2.554, None),  # 25
        (0.0, d26, None),
        (-55.3149, 2.589, 1.61669),
        (20.3875, 11.136, 1.48915),
        (-22.7793, 2.967, None),
        (-17.407, 2.255, 1.61639),  # 30
        (660.0, 5.164, None),
        (-361.4116, 9.28, 1.43985),
        (-21.6618, 0.3, None),
        (57.4166, 5.104, 1.43985),
        (-177.5066, 0.35, None),  # 35
        (61.7155, 4.849, 1.43985),
        (-672.762, d37, None),
        (0.0, 33.0, 1.61173),
        (0.0, 13.2, 1.51825),
        (0.0, 0.5, None),  # 40
        (0.0, d41, None),  # 41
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
