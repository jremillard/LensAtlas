"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 53.765  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (452.7156, 27.74, 1.56033),  # 1
    (-141.7872, 0.5, None),
    (-151.0406, 20.0, 1.56033),
    (-245.853, 12.008, None),
    (-177.211, 20.0, 1.56033),  # 5
    (367.7376, 25.097, None),
    (-131.612, 20.0, 1.56033),
    (1314.838, 26.715, None),
    (-159.9926, 20.002, 1.56033),
    (-203.1269, 1.495, None),  # 10
    (-839.6396, 29.218, 1.56033),
    (-230.1293, 0.58, None),
    (-13522.5101, 32.564, 1.56033),
    (-317.7889, 0.5, None),
    (1253.7297, 32.067, 1.56033),  # 15
    (-495.1945, 130.0, None),
    (0.0, -120.0, "mirror"),
    (559.1748, -20.0, 1.56033),
    (363.9048, -70.0, None),
    (0.0, -85.0, 1.56033),  # 20
    (0.0, 85.0, "mirror"),
    (0.0, 3.5, None),
    (-2201.1136, 20.0, 1.56033),
    (353.4924, 21.257, None),
    (-675.8569, -21.257, "mirror"),  # 25
    (353.4924, -20.0, 1.56033),
    (-2201.1136, -3.5, None),
    (0.0, -85.0, 1.56033),
    (0.0, -85.0, 1.56033),
    (0.0, -0.5, None),  # 30
    (-1162.8281, -20.0, 1.56033),
    (-221.5658, -11.01, None),
    (-371.6982, -38.075, 1.50146),
    (220.2687, -6.077, None),
    (180.8486, -50.0, 1.56033),  # 35
    (1209.7202, -0.5, None),
    (-691.0671, -50.0, 1.56033),
    (982.7157, -10.0, None),
    (0.0, -10.0, None),
    (-808.9152, -31.672, 1.50146),  # 40
    (286.8298, -8.572, None),
    (210.0, -25.0, 1.56033),
    (-731.9759, -0.5, None),
    (-553.6404, -36.275, 1.50146),
    (325.2309, -0.5, None),  # 45
    (2335.0558, -25.0, 1.56033),
    (-444.2185, -2.516, None),
    (-482.819, -37.178, 1.50146),
    (342.2166, -0.5, None),
    (-300.0, -28.36, 1.50146),  # 50
    (2097.0095, -0.5, None),
    (-140.1576, -46.939, 1.50146),
    (-578.8826, -9.388, None),
    (1142.7162, -50.0, 1.56033),
    (2461.6913, -0.5, None),  # 55
    (-278.7428, -50.0, 1.56033),
    (-878.9521, -22.097, None),  # 57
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
