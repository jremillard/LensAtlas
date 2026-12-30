"""Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 104.69561  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1364.36, 23.0, 1.50839),  # 1
    (-612.17411, 20.81278, None),
    (699.63988, 24.0, 1.50839),
    (-301.81026, 7.92536, None),
    (-248.0015, 20.0, 1.50839),  # 5
    (-614.52792, 1.0475, None),
    (332.05244, 27.0, 1.50839),
    (-582.52759, 0.97572, None),
    (232.12759, 24.0, 1.50839),
    (110.33434, 27.04713, None),  # 10
    (230.7959, 23.0, 1.50839),
    (-359.85171, 1.10686, None),
    (-1275.75999, 17.0, 1.50839),
    (127.98361, 18.767, None),
    (-569.83204, 12.9, 1.50839),  # 15
    (140.20359, 26.88549, None),
    (-108.7677, 15.0, 1.50839),
    (593.61218, 51.86789, None),
    (2324.85999, 35.0, 1.50839),
    (-163.53564, 14.91509, None),  # 20
    (-121.26603, 22.8, 1.50839),
    (-192.12364, 2.79782, None),
    (-4480.40997, 27.0, 1.50839),
    (-297.83388, 2.87255, None),
    (445.50685, 28.0, 1.50839),  # 25
    (-877.28296, 2.4978, None),
    (422.96766, 27.0, 1.50839),
    (-1570.03, 1.64701, None),
    (230.95785, 31.0, 1.50839),
    (3000.0, 8.60527, None),  # 30
    (1800.0, 21.0, 1.50839),
    (138.38357, 9.7689, None),
    (191.56081, 17.0, 1.50839),
    (157.70119, 31.54706, None),
    (-217.22866, 15.9, 1.50839),  # 35
    (294.71194, 41.93, None),
    (0.0, 14.76427, None),
    (-173.19975, 18.0, 1.50839),
    (-973.64548, 6.28784, None),
    (-467.87775, 23.0, 1.50839),  # 40
    (-215.12034, 1.14438, None),
    (2688.16, 23.0, 1.50839),
    (-320.4501, 2.92283, None),
    (441.22198, 40.0, 1.50839),
    (-347.09282, 9.43495, None),  # 45
    (-239.46132, 27.0, 1.50839),
    (-386.98159, 1.10071, None),
    (381.41679, 28.0, 1.50839),
    (-2576.25, 4.83032, None),
    (186.44642, 29.0, 1.50839),  # 50
    (570.80649, 3.29194, None),
    (138.75412, 39.9, 1.50839),
    (316.2644, 9.82671, None),
    (504.37073, 23.0, 1.50839),
    (80.2677, 7.04896, None),  # 55
    (91.17058, 71.0, 1.50839),
    (1553.61, 29.13809, None),  # 57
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
