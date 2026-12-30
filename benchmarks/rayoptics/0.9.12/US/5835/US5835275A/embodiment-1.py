"""Lithography lens with a concave mirror and an off-axis slit for 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 62
EPD = 1.0  # no value depends on it
DISTANCE = 49.998  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (369.115, 18.0, 1.56019),  # 1
    (245.893, 0.5, None),
    (227.674, 33.705, 1.50138),
    (-373.082, 18.803, None),
    (-324.258, 20.532, 1.56019),  # 5
    (332.817, 1.674, None),
    (340.581, 20.389, 1.56019),
    (604.75, 27.395, None),
    (0.0, 35.9, 1.56019),
    (0.0, 16.943, None),  # 10
    (391.176, 30.0, 1.50138),
    (-982.727, 6.592, None),
    (-417.793, 20.0, 1.56019),
    (-1216.731, 261.353, None),
    (478.547, 40.0, 1.50138),  # 15
    (-908.632, 11.323, None),
    (325.213, 20.0, 1.56019),
    (208.331, 48.917, None),
    (-196.257, 20.0, 1.56019),
    (1370.871, 0.5, None),  # 20
    (430.209, 42.793, 1.50138),
    (-366.694, 61.625, None),
    (247.465, 25.0, 1.56019),
    (286.274, 68.753, None),
    (508.228, 40.0, 1.56019),  # 25
    (-930.828, 27.931, None),
    (-313.824, 25.0, 1.56019),
    (-1017.267, 19.454, None),
    (-276.064, 25.0, 1.56019),
    (1335.454, 32.821, None),  # 30
    (-360.416, -32.821, "mirror"),
    (1335.454, -25.0, 1.56019),
    (-276.064, -19.454, None),
    (-1017.267, -25.0, 1.56019),
    (-313.824, -27.931, None),  # 35
    (-930.828, -40.0, 1.56019),
    (508.228, -68.753, None),
    (286.274, -25.0, 1.56019),
    (247.465, -61.625, None),
    (-366.694, -42.793, 1.50138),  # 40
    (430.209, -0.5, None),
    (1370.871, -20.0, 1.56019),
    (-196.257, -48.917, None),
    (208.331, -20.0, 1.56019),
    (325.213, -11.323, None),  # 45
    (-908.632, -40.0, 1.50138),
    (478.547, -261.353, None),
    (-1216.731, -20.0, 1.56019),
    (-417.793, -6.592, None),
    (-982.727, -30.0, 1.50138),  # 50
    (391.176, -1.943, None),
    (0.0, 236.637, "mirror"),
    (471.443, 36.09, 1.50138),
    (-1089.261, 3.979, None),
    (306.858, 20.0, 1.56019),  # 55
    (247.195, 312.806, None),
    (812.165, 25.0, 1.56019),
    (2628.418, 145.0, None),
    (0.0, -145.508, "mirror"),
    (-1094.809, -30.0, 1.56019),  # 60
    (1598.936, -30.114, None),
    (0.0, -81.437, None),
    (-266.544, -45.218, 1.50138),
    (2115.935, -0.55, None),
    (-213.134, -30.096, 1.56019),  # 65
    (-642.205, -15.142, None),
    (1328.716, -30.0, 1.56019),
    (-654.044, -1.236, None),
    (-210.004, -45.167, 1.56019),
    (-304.557, -19.703, None),  # 70
    (-166.497, -45.0, 1.56019),
    (-72.336, -6.218, None),
    (-71.786, -66.262, 1.56019),
    (2042.086, -17.0, None),  # 74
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
