"""US6008884A, example 2: lens for printing chips with ultraviolet light, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    16: (-2.932132, -2.64382e-09, -6.78762e-13, -8.36895e-18, -5.37613e-22, 0.0, 0.0, 0.0),
    34: (0.122316, -7.47792e-09, -5.77389e-13, -2.56679e-17, -2.56545e-22, 0.0, 0.0, 0.0),
    39: (2.181635, -1.08977e-09, 1.54837e-14, -1.07182e-18, 9.35404e-23, 1.74717e-27, -3.88438e-31, 1.18356e-35),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-417.40181, 18.0, 1.50839),  # 1
    (294.54444, 3.333675, None),
    (334.4587, 24.993761, 1.50839),
    (-339.46258, 0.5, None),
    (388.46405, 22.695257, 1.50839),  # 5
    (-475.96837, 0.5, None),
    (261.49728, 22.822544, 1.50839),
    (-1115.97742, 0.5, None),
    (212.83142, 29.172376, 1.50839),
    (124.37798, 17.392876, None),  # 10
    (398.03023, 13.0, 1.50839),
    (147.41084, 19.332678, None),
    (-791.18158, 13.0, 1.50839),
    (201.19761, 21.9224, None),
    (-247.90314, 13.0, 1.50839),  # 15
    (465.71573, 30.747889, None),
    (-130.57945, 13.011599, 1.50839),
    (-934.63444, 12.339136, None),
    (-407.40602, 25.381972, 1.50839),
    (-188.40893, 1.223561, None),  # 20
    (-1400.47996, 34.176948, 1.50839),
    (-252.53836, 0.5, None),
    (-17379.23724, 39.131937, 1.50839),
    (-300.0, 0.5, None),
    (606.80606, 39.230416, 1.50839),  # 25
    (-600.0, 0.5, None),
    (353.9651, 38.782843, 1.50839),
    (-2125.1137, 2.168618, None),
    (208.12823, 34.974979, 1.50839),
    (681.68307, 18.20499, None),  # 30
    (1293.20817, 14.08704, 1.50839),
    (150.44667, 33.112502, None),
    (-2376.89219, 13.177083, 1.50839),
    (157.22015, 46.101506, None),
    (-155.71365, 13.177083, 1.50839),  # 35
    (-849.18622, 27.476866, None),
    (-152.68796, 20.775187, 1.50839),
    (-8671.6972, 16.726849, None),
    (-661.58711, 25.875, 1.50839),
    (-204.76811, 2.156136, None),  # 40
    (0.0, 12.65, None),
    (5120.1444, 41.798891, 1.50839),
    (-294.95271, 0.5, None),
    (446.90928, 49.37387, 1.50839),
    (-451.259, 18.201385, None),  # 45
    (-280.36427, 21.961806, 1.50839),
    (-400.0, 4.804497, None),
    (387.56604, 34.446973, 1.50839),
    (2500.0, 4.429387, None),
    (273.26334, 35.779749, 1.50839),  # 50
    (1264.70932, 0.5, None),
    (161.0, 35.902736, 1.50839),
    (324.49673, 0.5, None),
    (144.97966, 30.031914, 1.50839),
    (292.80624, 9.28871, None),  # 55
    (550.0, 13.0, 1.50839),
    (88.32098, 26.733677, None),
    (86.45884, 61.662542, 1.50839),
    (502.09604, 14.728158, None),  # 59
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
