"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d1, d7, d15, d22, d37
    1: (50.134, 107.947, 3.0, 3.638, 0.002982071),
    2: (38.319, 77.883, 42.757, 5.759, 0.003438885),
    3: (43.946, 43.657, 69.242, 7.874, 0.003612297),
}


def rows(d1, d7, d15, d22, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (67.5689, 7.816, 1.48915),
        (-335.3716, 0.3, None),
        (140.638, 6.025, 1.61639),
        (45.2535, 8.81, None),  # 5
        (57.6476, 11.963, 1.43985),
        (109.013, d7, None),
        (140.905, 6.209, 1.61639),
        (59.1517, 5.421, None),
        (89.7738, 7.46, 1.43985),  # 10
        (-74.4487, 1.335, None),
        (-57.6329, 7.0, 1.61639),
        (-145.4391, 15.344, None),
        (312.0611, 8.089, 1.43985),
        (-66.7614, d15, None),  # 15
        (42.2336, 4.331, 1.69417),
        (254.0344, 0.3, None),
        (24.164, 9.326, 1.72538),
        (20.0169, 1.206, None),
        (36.3821, 2.0, 1.72538),  # 20
        (16.7574, 2.601, None),
        (0.0, d22, None),
        (-26.7471, 2.03, 1.61669),
        (24.0157, 5.463, 1.48915),
        (-17.659, 4.328, None),  # 25
        (-13.4729, 1.058, 1.61639),
        (93.0104, 4.726, None),
        (913.0291, 8.54, 1.43985),
        (-17.8834, 0.3, None),
        (81.9603, 6.985, 1.43985),  # 30
        (-64.2115, 3.523, None),
        (60.0466, 6.11, 1.43985),
        (-318.5459, 19.314, None),
        (0.0, 33.0, 1.61173),
        (0.0, 13.2, 1.51825),  # 35
        (0.0, 0.5, None),
        (0.0, d37, None),  # 37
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
