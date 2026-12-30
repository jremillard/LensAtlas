"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 36
EPD = 1.0  # no value depends on it
DISTANCE = 230.79  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (346.864, 52.255, 1.50138),  # 1
    (-843.918, 65.415, None),
    (842.334, 14.93, 1.56019),
    (171.613, 7.187, None),
    (180.001, 44.004, 1.50138),  # 5
    (273.777, 545.216, None),
    (-264.911, 8.883, 1.56019),
    (-741.422, 6.271, None),
    (-399.167, -6.271, "mirror"),
    (-741.422, -8.883, 1.56019),  # 10
    (-264.911, -545.216, None),
    (273.777, -44.004, 1.50138),
    (180.001, -7.187, None),
    (171.613, -14.93, 1.56019),
    (842.334, -65.415, None),  # 15
    (-843.918, -52.255, 1.50138),
    (346.864, -198.499, None),
    (-327.889, -42.768, 1.56019),
    (-248.377, -20.885, None),
    (-475.811, -58.08, 1.50138),  # 20
    (645.067, -19.8, None),
    (221.93, -39.6, 1.56019),
    (-935.365, -1.32, None),
    (-689.913, -55.44, 1.50138),
    (261.883, -593.356, None),  # 25
    (-1021.854, -42.829, 1.56019),
    (-496.092, -30.413, None),
    (-1373.015, -68.878, 1.56019),
    (3437.7, -0.086, None),
    (-618.452, -43.11, 1.56019),  # 30
    (-439.905, -42.443, None),
    (-733.511, -48.299, 1.56019),
    (-10489.054, -0.086, None),
    (-484.197, -55.0, 1.56019),
    (-1248.088, -206.685, None),  # 35
    (0.0, -187.633, None),
    (-523.727, -56.562, 1.50138),
    (625.607, -11.0, None),
    (440.96, -29.869, 1.56019),
    (566.474, -0.452, None),  # 40
    (-368.348, -40.255, 1.50138),
    (-1061.563, -0.324, None),
    (-129.43, -62.684, 1.56019),
    (-92.503, -4.689, None),
    (-98.755, -24.414, 1.50138),  # 45
    (-99.189, -11.31, None),
    (-107.296, -38.11, 1.50138),
    (8859.947, -2.066, None),
    (462.724, -19.779, 1.56019),
    (-206.121, -1.693, None),  # 50
    (-137.0, -26.816, 1.50138),
    (579.493, -1.986, None),
    (-448.26, -18.758, 1.50138),
    (-4288.596, -15.0, None),  # 54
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
