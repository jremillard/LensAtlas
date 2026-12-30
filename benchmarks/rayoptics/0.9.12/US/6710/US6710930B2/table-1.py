"""Lithography lens for 248 nm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 110.81398  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.349419e-10, -6.70357e-14, 1.41638e-17, -1.07368e-21),
    7: (0.0, -3.37203e-10, 2.10537e-13, -5.48794e-17, 5.16265e-21),
    17: (0.0, 1.65511e-11, -1.83674e-15, 1.08737e-19, -2.6508e-24),
    32: (0.0, 5.244e-12, -2.317e-16, 5.459e-21, -5.297e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2567.056, 15.0, 1.50839),  # 1
    (-256.49158, 1.0, None),
    (192.65125, 48.63702, 1.50839),
    (-861.44884, 1.0, None),
    (302.52998, 38.77688, 1.50839),  # 5
    (128.72273, 16.57298, None),
    (-353.74446, 15.0, 1.50839),
    (150.13109, 14.74738, None),
    (-331.08095, 48.27062, 1.50839),
    (250.11152, 26.53484, None),  # 10
    (-114.8827, 16.52377, 1.50839),
    (-573.62319, 10.85812, None),
    (-298.86655, 29.62395, 1.50839),
    (-159.6271, 2.68635, None),
    (7690.886, 40.43012, 1.50839),  # 15
    (-273.30318, 2.62944, None),
    (890.96746, 57.54386, 1.50839),
    (-316.75427, 29.18102, None),
    (305.13587, 75.71069, 1.50839),
    (-824.2493, 9.08297, None),  # 20
    (187.59132, 44.22802, 1.50839),
    (645.89151, 9.03493, None),
    (916.25554, 17.09467, 1.50839),
    (123.79423, 37.83706, None),
    (-198.70066, 15.0, 1.50839),  # 25
    (181.97835, 53.67063, None),
    (-123.95882, 19.4228, 1.50839),
    (-134.17246, 11.97961, None),
    (-153.57992, 50.55544, 1.50839),
    (-193.60916, 8.43569, None),  # 30
    (0.0, 4.8317, None),
    (-1546.157, 29.45051, 1.50839),
    (-338.02569, 1.0, None),
    (177.03486, 16.08219, 1.50839),
    (170.58898, 19.34588, None),  # 35
    (420.54438, 72.69678, 1.50839),
    (-612.39548, 22.67121, None),
    (312.58481, 42.07355, 1.50839),
    (7405.964, 6.57851, None),
    (194.28671, 40.21941, 1.50839),  # 40
    (390.43969, 2.87885, None),
    (112.26513, 46.11446, 1.50839),
    (85.80816, 37.73296, None),
    (81.95548, 18.45772, 1.50839),
    (148.20748, 3.74773, None),  # 45
    (217.07589, 17.23691, 1.50839),
    (121.46206, 5.87529, None),
    (125.09232, 20.12338, 1.50839),
    (1848.468, 15.00012, None),  # 49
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
