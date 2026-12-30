"""Projection zoom lens with an image inside, 29 elements, 15.7791 to 18.8478 mm, f/2.5032 to 2.5046. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 46
EPD = 0.79  # no value depends on it

POSITIONS = {  # d14, d18, d30, d33, d35, d45
    1: (3.5, 4.0739, 5.9771, 82.3079, 2.0, 2.0),
    2: (3.5, 4.0739, 5.9771, 71.207, 7.0208, 8.08),
    3: (3.5, 4.0739, 5.9771, 58.2442, 11.5349, 16.5286),
    4: (3.1581, 4.4157, 6.157, 82.128, 2.0, 2.0),
    5: (3.124, 4.4498, 6.1005, 71.0835, 7.0208, 8.08),
    6: (3.2117, 4.3621, 6.1249, 58.0964, 11.5349, 16.5286),
    7: (2.5291, 5.0448, 6.4822, 81.8027, 2.0, 2.0),
    8: (2.5419, 5.0319, 6.4041, 70.78, 7.0208, 8.08),
    9: (2.6795, 4.8943, 6.4019, 57.8195, 11.5349, 16.5286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.711, -1e-06, -5.25e-09, 2.48e-12, -3.33e-14),
}  # fmt: skip


def rows(d14, d18, d30, d33, d35, d45):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (118.3107, 6.0, 1.8042),  # 1
        (58.4276, 10.8776, None),
        (77.9176, 26.5758, 2.001),
        (83.2721, 0.2, None),
        (57.1273, 4.0, 1.58313),  # 5
        (16.0409, 21.0418, None),
        (194.9286, 28.0, 1.84139),
        (-438.146, 2.2008, None),
        (-27.1956, 12.3593, 1.84139),
        (227.7262, 1.1456, None),  # 10
        (-109.596, 4.8425, 1.72916),
        (-28.9728, 0.2, None),
        (53.8677, 10.6735, 1.437),
        (-37.1852, d14, None),
        (79.9752, 9.8193, 1.437),  # 15
        (-30.1758, 0.6027, None),
        (-29.464, 3.0, 1.84139),
        (-259.411, d18, None),
        (749.8122, 6.6666, 1.497),
        (-66.7077, 17.5544, None),  # 20
        (152.7199, 7.2323, 1.84666),
        (-149.065, 0.2, None),
        (33.7104, 11.4596, 1.84666),
        (158.1885, 3.0257, None),
        (-4504.14, 4.5988, 1.8061),  # 25
        (33.7038, 20.7922, None),
        (-34.3854, 3.0, 1.84666),
        (-576.499, 9.7401, None),
        (-54.6338, 9.2866, 1.91082),
        (-36.7612, d30, None),  # 30
        (-89.2723, 14.3951, 1.72825),
        (-44.789, 12.0, None),
        (0.0, d33, None),
        (206.6891, 6.145, 1.48749),
        (-139.063, d35, None),  # 35
        (-71.7241, 3.0, 1.91082),
        (-292.053, 6.7329, None),
        (208.8528, 3.0, 1.7725),
        (77.0832, 0.2, None),
        (74.2605, 12.7526, 1.437),  # 40
        (-59.8229, 0.2, None),
        (189.2688, 4.9689, 1.497),
        (-1088.05, 0.2, None),
        (166.1841, 4.1667, 1.48749),
        (428.5025, d45, None),  # 45
        (0.0, 0.6779, None),
        (-1443.38, 3.0, 1.7433),
        (220.9991, 29.6526, None),
        (76.8369, 8.3363, 1.84139),
        (-98.5493, 0.2, None),  # 50
        (-143.016, 3.0, 1.65844),
        (46.9613, 11.3479, None),
        (-34.3436, 19.1043, 1.64769),
        (136.908, 0.8345, None),
        (158.7202, 14.1737, 1.437),  # 55
        (-61.99, 0.2, None),
        (258.816, 15.1777, 1.437),
        (-74.4845, 0.2, None),
        (112.9, 12.5797, 1.437),
        (-260.816, 22.0, None),  # 60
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
