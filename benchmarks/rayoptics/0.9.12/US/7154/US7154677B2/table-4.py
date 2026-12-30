"""Lithography lens for 248 nm, NA 0.8, 3 aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.38  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 43.4557  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (0.0, -9.7452539e-08, 3.2591079e-12, 9.7426255e-17, -8.46124e-21, -1.2332031e-24, 1.4443713e-28),
    18: (-45.321787, 1.2027601e-08, -1.6206398e-12, -4.1686011e-16, 3.8440137e-20, -1.5095918e-24, -8.4812561e-29),
    26: (0.0, 5.3144137e-09, 2.1837618e-13, 2.2801998e-19, -8.7807963e-22, 4.2592446e-26, -8.5709164e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-273.19566, 7.0, 1.50838),  # 1
    (-277.09708, 0.7, None),
    (-861.38886, 8.9922, 1.50838),
    (-339.26281, 0.7, None),
    (118124.13719, 11.2867, 1.50838),  # 5
    (-365.70154, 0.7, None),
    (685.10936, 13.1651, 1.50838),
    (-485.98278, 0.7, None),
    (387.56973, 17.2335, 1.50838),
    (-473.09537, 0.7, None),  # 10
    (268.03965, 9.9216, 1.50838),
    (149.12863, 23.8122, None),
    (-184.82383, 7.0, 1.50838),
    (176.80719, 21.4194, None),
    (-186.59114, 7.0, 1.50838),  # 15
    (218.7357, 29.5024, None),
    (-129.31068, 7.0, 1.50838),
    (-531.44773, 17.2306, None),
    (-307.52016, 22.4527, 1.50838),
    (-148.36184, 0.7, None),  # 20
    (-1302.18676, 41.0516, 1.50838),
    (-162.48723, 0.7, None),
    (621.16978, 41.1387, 1.50838),
    (-294.49119, 0.7, None),
    (160.06951, 49.7378, 1.50838),  # 25
    (-2770.71439, 0.7, None),
    (152.16529, 16.7403, 1.50838),
    (106.43165, 39.9369, None),
    (-530.55958, 7.0, 1.50838),
    (170.63853, 31.4993, None),  # 30
    (-164.61084, 7.0, 1.50838),
    (262.65931, 36.2904, None),
    (-113.57141, 8.4328, 1.50838),
    (772.56149, 21.7682, None),
    (-278.33295, 16.489, 1.50838),  # 35
    (-198.24799, 0.8689, None),
    (-3464.64038, 37.59, 1.50838),
    (-214.63481, 1.1929, None),
    (2970.07848, 32.3261, 1.50838),
    (-350.93217, 2.5303, None),  # 40
    (1499.34256, 25.8265, 1.50838),
    (-561.19644, 0.0, None),
    (0.0, 0.751, None),
    (0.0, 0.0, None),
    (821.09016, 39.5191, 1.50838),  # 45
    (-1995.20557, 0.7, None),
    (337.02437, 41.8147, 1.50838),
    (-659.23025, 25.0233, None),
    (-242.66564, 7.0, 1.50838),
    (-891.1939, 9.7905, None),  # 50
    (-492.17516, 41.0678, 1.50838),
    (-242.55195, 0.7, None),
    (145.04614, 37.2406, 1.50838),
    (406.88892, 0.7008, None),
    (119.3128, 31.5532, 1.50838),  # 55
    (249.69473, 15.2917, None),
    (1411.93157, 7.87, 1.50838),
    (281.90273, 0.7011, None),
    (143.95136, 55.0835, 1.50838),
    (404.1398, 15.0, None),  # 60
    (0.0, 0.0001, None),  # 61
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
