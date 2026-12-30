"""Lithography lens with a concave mirror and two images for 193 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 77
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-497.01528, 15.0, 1.50138),  # 1
    (-2089.03221, 0.1, None),
    (4955.40172, 35.0, 1.56019),
    (-684.52303, 0.1, None),
    (373.53254, 40.0, 1.56019),  # 5
    (-458.84391, 32.494228, None),
    (-384.75862, 15.0, 1.56019),
    (399.06352, 11.499839, None),
    (0.0, 0.0, None),
    (0.0, 15.0, None),  # 10
    (0.0, 0.0, None),
    (0.0, 30.0, None),
    (0.0, 0.0, None),
    (0.0, 15.805933, None),
    (360.53651, 60.0, 1.50138),  # 15
    (-357.18478, 1.0, None),
    (-410.75622, 15.1, 1.56019),
    (272.78252, 3.0, None),
    (264.76319, 55.0, 1.50138),
    (-403.51844, 8.0, None),  # 20
    (-313.01237, 15.0, 1.56019),
    (-536.13663, 141.754498, None),
    (753.93969, 16.2, 1.56019),
    (350.20343, 24.941513, None),
    (502.28185, 22.5, 1.56019),  # 25
    (1917.58499, 72.939269, None),
    (696.45818, 25.92, 1.50138),
    (422.44154, 45.0, None),
    (-165.2993, 15.0, 1.56019),
    (-247.15361, 7.435035, None),  # 30
    (447.7697, 40.0, 1.56019),
    (-650.53438, 176.819005, None),
    (-207.03257, 15.0, 1.56019),
    (3807.25755, 27.0, None),
    (0.0, 0.0, None),  # 35
    (-316.26451, -27.0, "mirror"),
    (3807.25755, -15.0, 1.56019),
    (-207.03257, -176.819005, None),
    (-650.53438, -40.0, 1.56019),
    (447.7697, -7.435035, None),  # 40
    (-247.15361, -15.0, 1.56019),
    (-165.2993, -45.0, None),
    (422.44154, -25.92, 1.50138),
    (696.45818, -72.939269, None),
    (1917.58499, -22.5, 1.56019),  # 45
    (502.28185, -24.941513, None),
    (350.20343, -16.2, 1.56019),
    (753.93969, -141.754498, None),
    (-536.13663, -15.0, 1.56019),
    (-313.01237, -8.0, None),  # 50
    (-403.51844, -55.0, 1.50138),
    (264.76319, -3.0, None),
    (272.78252, -15.0, 1.56019),
    (-410.75622, -1.0, None),
    (-357.18478, -60.0, 1.50138),  # 55
    (360.53651, -15.805933, None),
    (0.0, 0.0, None),
    (0.0, -30.0, None),
    (0.0, 0.0, None),
    (0.0, 130.0, "mirror"),  # 60
    (408.08942, 20.0, 1.56019),
    (203.4902, 3.0, None),
    (207.52684, 30.0, 1.50138),
    (19354.35793, 0.1, None),
    (429.85442, 35.0, 1.56019),  # 65
    (-403.83438, 14.478952, None),
    (-353.0798, 15.0, 1.56019),
    (261.24968, 31.363884, None),
    (-219.57807, 23.0, 1.56019),
    (-348.23898, 1.990938, None),  # 70
    (502.56605, 40.0, 1.50138),
    (-747.25197, 421.724019, None),
    (638.73572, 29.16, 1.56019),
    (-809.3957, 0.079197, None),
    (316.5568, 32.805, 1.56019),  # 75
    (309.57052, 15.0, None),
    (0.0, 54.627545, None),
    (213.28576, 51.714105, 1.50138),
    (-7409.32571, 13.7781, None),
    (-616.12401, 39.0, 1.56019),  # 80
    (-1209.66082, 0.373771, None),
    (472.08983, 39.0, 1.56019),
    (1043.43948, 0.267894, None),
    (103.01598, 49.409891, 1.56019),
    (77.85822, 9.349712, None),  # 85
    (81.54405, 32.465682, 1.50138),
    (6656.48506, 3.0618, None),
    (-400.35184, 13.094819, 1.56019),
    (-922.72813, 1.399628, None),
    (1101.31959, 16.951746, 1.56019),  # 90
    (-554.93213, 1.641793, None),
    (1392.34272, 16.702978, 1.56019),
    (3939.24661, 15.0, None),  # 93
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
