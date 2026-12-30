"""Projection zoom lens with an image inside, 29 elements, 28.0988 to 34.4191 mm, f/2.505 to 2.507. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 46
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18, d30, d33, d35, d45
    1: (3.5, 27.5048, 1.2184, 80.9308, 2.0, 2.0),
    2: (3.5, 27.5048, 1.2184, 68.9152, 8.4566, 7.5589),
    3: (3.5, 27.5048, 1.2184, 56.1205, 14.0857, 14.7246),
    4: (3.2421, 27.7626, 1.3566, 80.7927, 2.0, 2.0),
    5: (3.089, 27.9157, 1.3029, 68.8307, 8.4566, 7.5589),
    6: (3.1792, 27.8256, 1.3263, 56.0126, 14.0857, 14.7246),
    7: (2.6895, 28.3152, 1.6072, 80.5421, 2.0, 2.0),
    8: (2.5629, 28.4418, 1.5305, 68.6031, 8.4566, 7.5589),
    9: (2.6905, 28.3142, 1.5308, 55.8081, 14.0857, 14.7246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.973, 3.64e-06, -2.38e-11, -5.6e-14, -4.24e-16),
}  # fmt: skip


def rows(d14, d18, d30, d33, d35, d45):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (-656.064, 5.0, 1.60342),  # 1
        (45.3758, 3.068, None),
        (46.5425, 14.9135, 1.8042),
        (191.6049, 0.2, None),
        (56.5377, 4.0, 1.525),  # 5
        (19.7064, 17.2085, None),
        (49.4787, 21.0, 1.84139),
        (52.7584, 10.6396, None),
        (-22.4814, 5.0988, 1.84139),
        (-137.693, 0.888, None),  # 10
        (-82.5889, 5.6684, 1.6968),
        (-27.8923, 0.2, None),
        (149.0052, 8.2639, 1.437),
        (-36.5439, d14, None),
        (154.0886, 10.8279, 1.437),  # 15
        (-33.5046, 0.2, None),
        (-33.8276, 3.0, 1.84139),
        (-77.2754, d18, None),
        (861.9723, 8.9991, 1.497),
        (-86.4796, 22.7441, None),  # 20
        (67.6685, 10.0365, 1.84666),
        (391.3697, 0.2, None),
        (37.4432, 10.7465, 1.84139),
        (55.9061, 4.1055, None),
        (126.4832, 9.5909, 1.8061),  # 25
        (32.6671, 21.0051, None),
        (-37.2255, 3.6662, 1.84139),
        (-576.499, 10.8649, None),
        (-36.6964, 8.4869, 1.84139),
        (-36.7843, d30, None),  # 30
        (-203.449, 12.3712, 1.84666),
        (-50.2529, 12.0, None),
        (0.0, d33, None),
        (148.5076, 7.2569, 1.48749),
        (-168.485, d35, None),  # 35
        (-94.9147, 3.0, 1.8061),
        (-270.052, 0.7616, None),
        (-2984.09, 3.0, 1.8061),
        (86.2081, 0.2, None),
        (81.2666, 15.0258, 1.437),  # 40
        (-66.0493, 0.2, None),
        (154.4512, 5.6237, 1.497),
        (-443.437, 0.2, None),
        (107.0246, 4.7075, 1.48749),
        (270.0648, d45, None),  # 45
        (0.0, 1.1545, None),
        (-360.513, 3.0, 1.7433),
        (165.5117, 25.7366, None),
        (86.5679, 8.4491, 1.84139),
        (-95.6709, 0.2, None),  # 50
        (-146.607, 3.0, 1.63854),
        (52.233, 11.976, None),
        (-35.9824, 20.0137, 1.62004),
        (141.3419, 0.8106, None),
        (160.2086, 15.7633, 1.437),  # 55
        (-62.38, 0.2, None),
        (258.7058, 15.5491, 1.437),
        (-83.2405, 0.2, None),
        (108.6175, 13.0242, 1.437),
        (-375.244, 22.0, None),  # 60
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
