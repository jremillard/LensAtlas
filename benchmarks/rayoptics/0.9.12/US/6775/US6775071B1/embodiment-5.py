"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d1, d7, d15, d21, d37
    1: (42.96, 105.48, 3.0, 2.679, 0.00568174),
    2: (38.372, 70.527, 40.551, 4.67, 0.00723658),
    3: (47.817, 33.769, 66.211, 6.322, 0.01061802),
}


def rows(d1, d7, d15, d21, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (53.6678, 7.85, 1.48915),
        (0.0, 0.3, None),
        (74.4381, 6.0, 1.61639),
        (34.5362, 8.043, None),  # 5
        (39.1043, 4.857, 1.43985),
        (52.1576, d7, None),
        (149.054, 6.0, 1.61639),
        (50.6084, 6.908, None),
        (78.4447, 9.096, 1.43985),  # 10
        (-67.1214, 1.239, None),
        (-55.5198, 7.0, 1.61639),
        (-130.4767, 17.549, None),
        (526.4312, 10.495, 1.43985),
        (-60.7655, d15, None),  # 15
        (42.8799, 4.607, 1.69417),
        (241.5957, 0.3, None),
        (24.0062, 9.266, 1.72538),
        (20.063, 1.423, None),
        (37.0493, 2.0, 1.72538),  # 20
        (16.8163, d21, None),
        (0.0, 3.685, None),
        (-27.7248, 2.0, 1.61669),
        (25.1231, 5.991, 1.48915),
        (-18.8837, 4.943, None),  # 25
        (-14.1386, 0.553, 1.61639),
        (103.4372, 4.61, None),
        (946.2142, 8.426, 1.43985),
        (-18.1453, 0.3, None),
        (79.1515, 7.21, 1.43985),  # 30
        (-65.2376, 5.64, None),
        (63.029, 6.581, 1.43985),
        (-291.4522, 19.405, None),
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
