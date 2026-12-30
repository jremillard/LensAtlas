"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 93.000141  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 22.730656, 1.508379),  # 1
    (-348.22215, 0.927615, None),
    (398.79364, 20.579296, 1.508379),
    (-581.53986, 0.619113, None),
    (272.40981, 23.572987, 1.508379),  # 5
    (-438.22424, 2.029472, None),
    (-335.26916, 12.5, 1.508379),
    (-899.84281, 0.539164, None),
    (268.78253, 19.433439, 1.508379),
    (-724.85365, 0.5, None),  # 10
    (0.0, 12.5, 1.508379),
    (85.12202, 18.65665, None),
    (-664.96082, 11.0, 1.508379),
    (123.69106, 19.866522, None),
    (-136.08667, 12.5, 1.508379),  # 15
    (0.0, 24.26938, None),
    (-194.98556, 12.5, 1.508379),
    (0.0, 5.661843, None),
    (-475.4161, 19.92382, 1.508379),
    (-190.30869, 1.48448, None),  # 20
    (1288.578, 28.947007, 1.508379),
    (-234.25074, 0.52028, None),
    (633.57789, 31.713881, 1.508379),
    (-280.90539, 0.5, None),
    (743.17377, 18.515699, 1.508379),  # 25
    (-1319.53706, 0.5, None),
    (326.05469, 21.838808, 1.508379),
    (0.0, 0.5, None),
    (182.52177, 30.0905, 1.508379),
    (-1644.04641, 0.5, None),  # 30
    (0.0, 12.5, 1.508379),
    (279.99433, 8.565043, None),
    (0.0, 12.5, 1.508379),
    (125.72991, 25.17899, None),
    (-175.79443, 12.5, 1.508379),  # 35
    (191.70845, 28.866473, None),
    (-126.73258, 12.5, 1.508379),
    (0.0, 17.361655, None),
    (-301.59039, 20.648121, 1.508379),
    (-175.00354, 19.357628, None),  # 40
    (0.0, 16.452562, None),
    (-3151.52899, 26.151894, 1.508379),
    (-281.96664, 0.5, None),
    (1703.96335, 37.0, 1.508379),
    (-268.6719, 0.5, None),  # 45
    (369.87688, 18.0, 1.508379),
    (223.6658, 10.037497, None),
    (334.59631, 37.859082, 1.508379),
    (-486.17073, 0.5, None),
    (147.19273, 42.495143, 1.508379),  # 50
    (559.7146, 0.5, None),
    (126.02818, 25.94952, 1.508379),
    (186.46087, 0.5, None),
    (126.28361, 18.000337, 1.508379),
    (143.95233, 18.67888, None),  # 55
    (423.71558, 12.51808, 1.508379),
    (66.16686, 12.505721, None),
    (132.0733, 23.776208, 1.508379),
    (-764.01444, 5.056036, None),
    (0.0, 10.0, 1.508379),  # 60
    (75.38687, 0.5, None),
    (53.64362, 27.120375, 1.508379),
    (0.0, 16.999929, None),  # 63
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
