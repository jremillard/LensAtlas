"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 80.374  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    42: (-1.24035, 2.796584e-07, -2.375848e-10, 1.012624e-12, -9.704745e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1043.71, 88.597, 1.5084),  # 1
    (-251.9259, 0.869, None),
    (214.6715, 45.354, 1.5084),
    (-527.5931, 0.805, None),
    (339.041, 7.148, 1.5084),  # 5
    (119.9769, 20.589, None),
    (-513.5016, 6.469, 1.5084),
    (370.4852, 14.053, None),
    (-493.2523, 10.739, 1.5084),
    (311.7938, 36.894, None),  # 10
    (-78.7992, 10.724, 1.5084),
    (535.3653, 8.195, None),
    (6096.246, 39.479, 1.5084),
    (-151.846, 0.827, None),
    (541.8596, 48.739, 1.5084),  # 15
    (-231.6198, 0.821, None),
    (468.0735, 38.476, 1.5084),
    (-550.7152, 0.821, None),
    (391.2085, 25.66, 1.5084),
    (-1843.0508, 0.821, None),  # 20
    (201.4257, 24.826, 1.5084),
    (763.0175, 63.432, None),
    (-850.667, 7.804, 1.5084),
    (94.7518, 27.586, None),
    (-145.5262, 10.268, 1.5084),  # 25
    (410.8385, 48.747, None),
    (-69.9031, 10.555, 1.5084),
    (2477.589, 10.405, None),
    (-311.1732, 22.756, 1.5084),
    (-131.8814, 1.231, None),  # 30
    (-6862.7408, 32.505, 1.5084),
    (-142.2005, 0.821, None),
    (594.5368, 44.464, 1.5084),
    (-336.946, 0.821, None),
    (233.2823, 30.775, 1.5084),  # 35
    (1678.8294, 0.821, None),
    (150.491, 33.272, 1.5084),
    (322.4344, 0.823, None),
    (100.4797, 61.637, 1.5084),
    (70.0396, 50.454, None),  # 40
    (44.7238, 18.586, 1.5084),
    (93.5811, 10.952, None),  # 42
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
