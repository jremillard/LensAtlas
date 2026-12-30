"""Lithography lens for the i line (365 nm), NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.01  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 92.99988  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, 1.612625),  # 1
    (237.71526, 12.418693, None),
    (0.0, 24.988606, 1.666368),
    (-301.53122, 0.5, None),
    (868.61046, 16.234336, 1.612625),  # 5
    (-1360.6769, 0.5, None),
    (385.4928, 19.051911, 1.612625),
    (0.0, 8.162747, None),
    (-451.6134, 15.0, 1.612625),
    (-311.09309, 0.5, None),  # 10
    (235.39758, 35.487889, 1.511828),
    (-619.46851, 6.806746, None),
    (0.0, 23.646479, 1.580136),
    (-343.90232, 0.5, None),
    (0.0, 15.0, 1.627413),  # 15
    (114.63393, 21.449272, None),
    (-280.61199, 15.0, 1.666368),
    (152.7942, 26.1827, None),
    (-116.1863, 18.493614, 1.579186),
    (-2323.46801, 9.154203, None),  # 20
    (-252.49824, 20.368378, 1.635999),
    (-189.75526, 0.5, None),
    (-612.48512, 23.879108, 1.627413),
    (-198.01282, 0.5, None),
    (945.47042, 19.404518, 1.627413),  # 25
    (-900.86879, 0.5, None),
    (1025.23585, 32.000616, 1.627413),
    (-268.99841, 0.5, None),
    (269.68643, 22.960847, 1.627413),
    (483.48088, 0.781933, None),  # 30
    (127.62096, 32.565548, 1.579186),
    (122.10278, 23.643884, None),
    (214.86408, 20.02105, 1.666368),
    (111.58487, 30.817116, None),
    (-140.79037, 15.0, 1.535755),  # 35
    (340.38842, 25.178695, None),
    (-102.17268, 15.0, 1.635999),
    (0.0, 1.665582, None),
    (1986.69296, 35.455358, 1.511828),
    (-139.26401, 15.12466, None),  # 40
    (0.0, 21.760185, None),
    (-646.16452, 25.226605, 1.612625),
    (-218.52219, 0.5, None),
    (444.51976, 26.923728, 1.612625),
    (-1144.12267, 0.5, None),  # 45
    (412.10911, 31.608519, 1.612625),
    (-666.64143, 9.776462, None),
    (-317.37609, 15.0, 1.619289),
    (1431.67986, 14.924069, None),
    (334.01367, 35.016253, 1.627413),  # 50
    (-661.71392, 0.5, None),
    (160.13675, 31.883136, 1.511828),
    (503.68413, 0.5, None),
    (124.53437, 31.320164, 1.511828),
    (370.75353, 5.08264, None),  # 55
    (1089.69531, 20.406667, 1.635999),
    (77.41066, 9.050057, None),
    (125.43293, 26.761522, 1.511828),
    (-1439.22153, 3.078811, None),
    (0.0, 25.948117, 1.635999),  # 60
    (75.9861, 0.767338, None),
    (59.76587, 23.52136, 1.635999),
    (0.0, 14.999853, None),  # 63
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
