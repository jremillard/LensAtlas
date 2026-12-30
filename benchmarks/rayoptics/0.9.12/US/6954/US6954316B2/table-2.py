"""Lithography lens for 193 nm, NA 0.75, one aspheric surface. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 31.9993  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    21: (10.137327, 4.0139591e-08, 1.1813452e-13, 4.5259406e-17, -2.9594696e-21, 1.1174027e-24, -6.2923814e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 14.5311, 0.999982),  # 1
    (-168.0171, 7.0, 1.560289),
    (494.67225, 7.8655, 0.999712),
    (2470.60478, 17.5906, 1.560289),
    (-238.16599, 0.7, 0.999712),  # 5
    (1299.55339, 17.5821, 1.560289),
    (-301.66419, 0.7, 0.999712),
    (481.31484, 18.6248, 1.560289),
    (-473.57399, 0.7, 0.999712),
    (266.88043, 21.7634, 1.560289),  # 10
    (-708.35185, 0.7, 0.999712),
    (214.11073, 26.1927, 1.560289),
    (100.96743, 23.5803, 0.999712),
    (-1862.02312, 6.3, 1.560289),
    (134.04061, 23.1274, 0.999712),  # 15
    (-258.8671, 6.3, 1.560289),
    (209.11797, 4.1357, 0.999712),
    (260.76414, 10.0, 1.560289),
    (306.31791, 26.7167, 0.999712),
    (-150.53952, 8.0, 1.560289),  # 20
    (-343.08973, 12.2234, 0.999712),
    (-255.62602, 14.5522, 1.501436),
    (-155.60089, 0.7135, 0.999712),
    (2570.44473, 36.4559, 1.560289),
    (-197.3411, 0.7, 0.999712),  # 25
    (658.21211, 37.533, 1.560289),
    (-304.78835, 12.5228, 0.999712),
    (165.31624, 40.9031, 1.560289),
    (-4380.57486, 4.7796, 0.999712),
    (229.18415, 15.0, 1.560289),  # 30
    (127.94022, 29.9427, 0.999712),
    (-406.54392, 6.3, 1.560289),
    (319.24233, 21.1149, 0.999712),
    (-194.65176, 6.3, 1.560289),
    (181.88877, 36.3561, 0.999712),  # 35
    (-117.18877, 6.3, 1.560289),
    (1557.90278, 19.4997, 0.999712),
    (-219.93598, 13.5189, 1.560289),
    (-188.67644, 0.7, 0.999712),
    (-1338.43234, 33.3397, 1.560289),  # 40
    (-203.66807, 0.7, 0.999712),
    (940.74664, 37.9766, 1.560289),
    (-328.34415, 7.0063, 0.999712),
    (0.0, 0.0, 0.999712),
    (852.93737, 33.9995, 1.560289),  # 45
    (-429.06783, 0.7, 0.999712),
    (293.26753, 39.6485, 1.560289),
    (-1122.40839, 25.1587, 0.999712),
    (-250.45086, 12.0, 1.560289),
    (-2403.16353, 15.7564, 0.999712),  # 50
    (-418.77311, 35.6541, 1.560289),
    (-229.5138, 0.7, 0.999712),
    (157.59158, 29.5131, 1.560289),
    (411.55925, 0.7, 0.999712),
    (135.23398, 26.6934, 1.560289),  # 55
    (312.28548, 12.0796, 0.999712),
    (1974.55831, 12.0, 1.560289),
    (304.24095, 0.7, 0.999712),
    (135.28036, 33.4905, 1.560289),
    (56.37313, 1.2983, 0.999712),  # 60
    (53.46309, 33.2706, 1.501436),
    (351.0741, 3.0893, 0.999712),
    (0.0, 3.0, 1.560289),
    (0.0, 12.0, 0.999982),  # 64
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


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
