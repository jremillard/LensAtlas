"""Lithography lens for 248 nm, NA 0.75, 2 aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.38  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 48.6148  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (173.37407, 1.5292522e-08, 1.8756271e-12, -4.0702661e-17, 2.6176919e-20, -3.6300252e-24, 4.2405765e-28),
    20: (3.6949981, 2.0355563e-08, -2.2884234e-12, -2.3852614e-17, -1.9091022e-20, 2.7737562e-24, -2.9709625e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-140.92104, 7.0, 1.50838),  # 1
    (-4944.48962, 4.519, None),
    (-985.90856, 16.4036, 1.50838),
    (-191.79393, 0.75, None),
    (18376.81346, 16.588, 1.50838),  # 5
    (-262.28779, 0.75, None),
    (417.82018, 21.131, 1.50838),
    (-356.76055, 0.75, None),
    (185.38468, 23.3034, 1.50838),
    (-1198.6155, 0.75, None),  # 10
    (192.1395, 11.8744, 1.50838),
    (101.1561, 27.6353, None),
    (-404.17514, 7.0, 1.50838),
    (129.70591, 24.1893, None),
    (-235.98146, 7.0584, 1.50838),  # 15
    (-203.8845, 0.75, None),
    (-241.72595, 7.0, 1.50838),
    (196.25453, 33.3115, None),
    (-122.14995, 7.0, 1.50838),
    (-454.65265, 10.884, None),  # 20
    (-263.01247, 22.6024, 1.50838),
    (-149.71102, 1.6818, None),
    (-23862.31899, 43.268, 1.50838),
    (-166.87798, 0.75, None),
    (340.3767, 44.9408, 1.50838),  # 25
    (-355.50943, 0.75, None),
    (160.11879, 41.8646, 1.50838),
    (4450.50491, 0.75, None),
    (172.51429, 14.8261, 1.50838),
    (116.8849, 35.91, None),  # 30
    (-395.46894, 7.0, 1.50838),
    (178.01469, 28.001, None),
    (-176.03301, 7.0, 1.50838),
    (188.41213, 36.7224, None),
    (-112.4382, 7.0059, 1.50838),  # 35
    (683.4233, 17.144, None),
    (-350.01763, 19.1569, 1.50838),
    (-194.58551, 0.7514, None),
    (-8249.50149, 35.3656, 1.50838),
    (-213.8882, 0.75, None),  # 40
    (657.56358, 31.3375, 1.50838),
    (-428.74102, 0.0, None),
    (0.0, 2.842, None),
    (0.0, 0.0, None),
    (820.30582, 27.7457, 1.50838),  # 45
    (-520.84842, 18.4284, None),
    (330.19065, 37.7586, 1.50838),
    (-672.92481, 23.8692, None),
    (-233.67936, 10.0, 1.50838),
    (-538.42627, 10.4141, None),  # 50
    (-340.26626, 21.8583, 1.50838),
    (-224.85666, 0.75, None),
    (146.87143, 34.5675, 1.50838),
    (436.70958, 0.75, None),
    (135.52861, 29.8244, 1.50838),  # 55
    (284.57463, 18.9234, None),
    (-7197.04545, 11.8089, 1.50838),
    (268.01973, 0.75, None),
    (100.56453, 27.8623, 1.50838),
    (43.02551, 2.0994, None),  # 60
    (42.30652, 30.9541, 1.50838),
    (262.65551, 1.9528, None),
    (0.0, 12.0, None),  # 63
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
