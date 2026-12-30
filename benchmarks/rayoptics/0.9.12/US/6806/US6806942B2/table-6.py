"""Lithography lens for the mercury i line, NA 0.65, one aspheric surface. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    21: (10.1373, 4.0139591e-08, 1.1813452e-13, 4.5259406e-17, -2.9594697e-21, 1.1174026e-24, -6.2923812e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.509726858, 0.999982),  # 1
    (-345.837608233, 20.937634434, 1.50393369),
    (-138.710240702, 4.139495305, 0.999756),
    (-117.590857172, 7.0, 1.50393369),
    (-231.054862836, 0.7, 0.999756),  # 5
    (-579.679241805, 28.686881101, 1.50393369),
    (-137.166922545, 0.7, 0.999756),
    (120.364915645, 24.197329481, 1.50393369),
    (1050.735539941, 0.7, 0.999756),
    (199.473249572, 7.0, 1.50393369),  # 10
    (100.241943039, 11.872055781, 0.999756),
    (220.743162395, 7.0, 1.50393369),
    (109.954107613, 20.291682547, 0.999756),
    (-366.690835026, 7.0, 1.50393369),
    (168.903118236, 22.511779576, 0.999756),  # 15
    (-139.218031623, 8.985080714, 1.50393369),
    (-123.5674, 2.5, 0.999756),
    (-128.783147634, 13.174515048, 1.50393369),
    (277.363638285, 16.146941688, 0.999756),
    (-374.603552926, 11.576860915, 1.47449062),  # 20
    (-343.08973, 0.711044489, 0.999756),
    (-420.199838469, 18.542914675, 1.50393369),
    (-155.539539836, 17.496701961, 0.999756),
    (1333.80909329, 36.124714972, 1.50393369),
    (-185.832172282, 0.7, 0.999756),  # 25
    (250.721900038, 41.103381343, 1.50393369),
    (-332.445610329, 0.7, 0.999756),
    (116.444713685, 47.036743919, 1.50393369),
    (111.619277578, 16.476537641, 0.999756),
    (447.447071546, 7.025570125, 1.57916392),  # 30
    (129.972246168, 6.762847605, 0.999756),
    (209.060715792, 6.0, 1.57916392),
    (142.896213121, 23.909037803, 0.999756),
    (-143.341221627, 6.0, 1.57916392),
    (229.232144802, 26.400382259, 0.999756),  # 35
    (-102.036060134, 6.945363072, 1.57916392),
    (657.537737065, 12.681324161, 0.999756),
    (-530.143894386, 27.703305073, 1.50393369),
    (-159.801566428, 0.7, 0.999756),
    (765.615799963, 32.449421705, 1.50393369),  # 40
    (-230.21950074, 25.661035204, 0.999756),
    (-2006.326386923, 23.268749957, 1.50393369),
    (-281.880872075, 7.0, 0.999756),
    (0.0, 0.0, 0.999756),
    (812.988201022, 25.496187393, 1.50393369),  # 45
    (-483.887830132, 0.7, 0.999756),
    (409.386219611, 30.113836534, 1.50393369),
    (-620.224929129, 13.212599489, 0.999756),
    (-277.990919522, 10.0, 1.57916392),
    (264.328541579, 10.759380926, 0.999756),  # 50
    (259.384813207, 56.002902356, 1.50393369),
    (-293.158581481, 0.7, 0.999756),
    (187.83497474, 29.248655554, 1.50393369),
    (817.29335984, 0.7, 0.999756),
    (147.554780891, 37.816848863, 1.50393369),  # 55
    (-1882.512255332, 4.274618665, 0.999756),
    (-689.15532267, 8.806734917, 1.57916392),
    (94.754605161, 0.7, 0.999756),
    (91.187562936, 50.682577356, 1.47449062),
    (130.370092405, 0.700941997, 0.999756),  # 60
    (82.829181894, 56.332404098, 1.47449062),
    (1067.571768894, 1.722932437, 0.999756),
    (0.0, 5.0, 1.47449062),
    (0.0, 12.00032, 0.999982),  # 64
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
