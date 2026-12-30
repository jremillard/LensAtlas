"""Projection zoom lens with an image inside, 29 elements, 21.956 to 28.2116 mm, f/2.504 to 2.5068. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 46
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18, d30, d33, d35, d45
    1: (3.5, 22.0847, 3.3195, 79.6946, 2.0, 2.0),
    2: (3.5, 22.0847, 3.3195, 64.1547, 10.6202, 8.9196),
    3: (3.5, 22.0847, 3.3195, 47.8148, 17.6792, 18.2005),
    4: (3.211, 22.3737, 3.4543, 79.5598, 2.0, 2.0),
    5: (3.034, 22.5507, 3.3805, 64.0937, 10.6202, 8.9196),
    6: (3.2411, 22.3436, 3.424, 47.7103, 17.6792, 18.2005),
    7: (2.6681, 22.9166, 3.7029, 79.3112, 2.0, 2.0),
    8: (2.5284, 23.0563, 3.6023, 63.8719, 10.6202, 8.9196),
    9: (2.7802, 22.8045, 3.6185, 47.5158, 17.6792, 18.2005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.98, 3.86e-06, -5.26e-10, -1.89e-12, -3.41e-15),
}  # fmt: skip


def rows(d14, d18, d30, d33, d35, d45):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (1566.213, 5.0, 1.56732),  # 1
        (50.4642, 5.2599, None),
        (60.3617, 14.264, 1.8042),
        (186.7145, 0.2, None),
        (62.3334, 4.0, 1.5176),  # 5
        (19.2718, 18.3912, None),
        (69.2944, 21.0, 1.84139),
        (81.9474, 12.4326, None),
        (-23.122, 4.9867, 1.84139),
        (-196.311, 1.0239, None),  # 10
        (-79.0965, 5.5792, 1.72916),
        (-26.9757, 0.2, None),
        (91.423, 8.6607, 1.437),
        (-36.6678, d14, None),
        (120.8847, 10.5867, 1.437),  # 15
        (-33.5863, 0.5438, None),
        (-33.2628, 3.0, 1.84139),
        (-102.948, d18, None),
        (371.5186, 8.6914, 1.497),
        (-92.0884, 18.705, None),  # 20
        (67.6708, 10.283, 1.84666),
        (695.7607, 0.2, None),
        (36.4317, 10.6602, 1.84666),
        (69.2215, 3.3563, None),
        (155.025, 9.9187, 1.90366),  # 25
        (30.8893, 18.6872, None),
        (-37.3495, 3.0, 1.84666),
        (-576.499, 10.649, None),
        (-43.0978, 8.6626, 1.76182),
        (-38.2896, d30, None),  # 30
        (-122.818, 13.4628, 1.84666),
        (-46.5597, 12.0, None),
        (0.0, d33, None),
        (144.3081, 7.2259, 1.48749),
        (-170.905, d35, None),  # 35
        (-100.506, 3.0, 1.90366),
        (-828.752, 1.8955, None),
        (484.9338, 3.0, 1.8061),
        (85.6041, 0.2, None),
        (81.097, 19.643, 1.437),  # 40
        (-65.4274, 0.2, None),
        (182.2892, 5.3394, 1.497),
        (-462.549, 0.2, None),
        (116.1663, 4.999, 1.48749),
        (483.7295, d45, None),  # 45
        (0.0, 0.7496, None),
        (-933.889, 3.0, 1.7433),
        (130.809, 21.5887, None),
        (70.684, 8.9114, 1.84139),
        (-100.786, 0.2, None),  # 50
        (-138.501, 3.0, 1.63854),
        (47.7388, 12.0688, None),
        (-35.9132, 21.0, 1.64769),
        (140.5798, 0.8751, None),
        (163.1947, 17.9493, 1.437),  # 55
        (-62.7453, 0.2, None),
        (265.2442, 16.1256, 1.437),
        (-82.8947, 0.2, None),
        (107.2858, 13.6246, 1.437),
        (-378.576, 22.0, None),  # 60
        (0.0, 153.8, 1.5168),
        (0.0, 3.0, None),  # 62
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = abs(focal_length(lens))
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = abs(focal_length(lens))
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = abs(focal_length(lens))
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = abs(focal_length(lens))
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = abs(focal_length(lens))
table = rows(*POSITIONS[9])
lens = build(table)
out["f_9"] = abs(focal_length(lens))
print(json.dumps(out))
