"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 111.911  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-640.856, 25.052, 1.5084),  # 1
    (-201.3946, 0.916, None),
    (200.8206, 55.783, 1.5084),
    (-426.0199, 0.848, None),
    (552.041, 10.513, 1.5084),  # 5
    (181.9271, 18.101, None),
    (-362.9705, 6.813, 1.5084),
    (272.4238, 31.271, None),
    (-1373.4347, 11.31, 1.5084),
    (231.8733, 33.558, None),  # 10
    (-80.6736, 11.294, 1.5084),
    (561.4486, 8.395, None),
    (7776.9451, 39.474, 1.5084),
    (-155.3822, 0.871, None),
    (578.3969, 42.753, 1.5084),  # 15
    (-224.712, 0.865, None),
    (519.4619, 27.661, 1.5084),
    (-585.1361, 0.865, None),
    (434.8598, 21.928, 1.5084),
    (-1518.847, 0.865, None),  # 20
    (204.6036, 23.631, 1.5084),
    (817.4877, 71.724, None),
    (-793.629, 8.218, 1.5084),
    (100.6732, 25.059, None),
    (-181.6364, 10.814, 1.5084),  # 25
    (342.5369, 53.305, None),
    (-72.578, 11.116, 1.5084),
    (2312.795, 11.602, None),
    (-301.4732, 22.614, 1.5084),
    (-140.243, 1.296, None),  # 30
    (-5376.0587, 36.747, 1.5084),
    (-146.2354, 0.865, None),
    (641.9743, 49.864, 1.5084),
    (-344.209, 0.865, None),
    (249.0052, 27.017, 1.5084),  # 35
    (1968.103, 0.865, None),
    (160.7579, 28.435, 1.5084),
    (341.1087, 0.867, None),
    (106.4499, 70.093, 1.5084),
    (73.6346, 54.9, None),  # 40
    (44.8018, 16.645, 1.5084),
    (96.0196, 12.413, None),  # 42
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
