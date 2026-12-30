"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 54.081  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (398.3485, 28.311, 1.56033),  # 1
    (-152.8815, 2.063, None),
    (-173.203, 20.0, 1.56033),
    (-326.9423, 11.213, None),
    (-170.2973, 20.0, 1.56033),  # 5
    (362.9306, 25.513, None),
    (-138.0061, 20.0, 1.56033),
    (1892.01, 27.294, None),
    (-161.4599, 20.0, 1.56033),
    (-198.3378, 1.184, None),  # 10
    (-828.9687, 28.894, 1.56033),
    (-249.2427, 0.5, None),
    (-23177.5408, 35.081, 1.56033),
    (-317.2272, 0.5, None),
    (1512.1115, 33.664, 1.56033),  # 15
    (-483.6264, 130.0, None),
    (0.0, -120.0, "mirror"),
    (796.8761, -20.0, 1.56033),
    (450.3279, -70.0, None),
    (0.0, -95.0, 1.56033),  # 20
    (0.0, 95.0, "mirror"),
    (0.0, 7.148, None),
    (-959.9139, 20.0, 1.56033),
    (449.7724, 23.26, None),
    (-657.1603, -23.26, "mirror"),  # 25
    (449.7724, -20.0, 1.56033),
    (-959.9139, -7.148, None),
    (0.0, -95.0, 1.56033),
    (0.0, -95.0, 1.56033),
    (0.0, -12.646, None),  # 30
    (-554.2348, -20.0, 1.56033),
    (-210.2061, -10.431, None),
    (-309.6006, -42.056, 1.50146),
    (273.3497, -8.063, None),
    (205.2258, -48.157, 1.56033),  # 35
    (2137.1537, -0.5, None),
    (-530.138, -28.399, 1.56033),
    (3747.0381, -10.0, None),
    (0.0, -10.0, None),
    (-1094.8819, -34.8, 1.50146),  # 40
    (261.4998, -7.426, None),
    (210.046, -25.0, 1.56033),
    (-960.1124, -0.5, None),
    (-641.9375, -35.113, 1.50146),
    (372.0247, -0.5, None),  # 45
    (6632.0219, -25.0, 1.56033),
    (-428.2145, -0.5, None),
    (-427.645, -41.337, 1.50146),
    (348.6989, -0.5, None),
    (-297.7933, -29.818, 1.50146),  # 50
    (2122.4873, -0.5, None),
    (-133.2424, -45.8, 1.50146),
    (-638.3334, -8.952, None),
    (1231.5328, -50.0, 1.56033),
    (1848.6592, -0.5, None),  # 55
    (-320.7237, -50.0, 1.56033),
    (-705.3151, -15.167, None),  # 57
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
