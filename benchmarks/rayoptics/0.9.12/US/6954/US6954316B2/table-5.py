"""Lithography lens for 351 nm, NA 0.7, all surfaces spheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 351.1  # nm
STOP = 43
EPD = 1.0  # no value depends on it
DISTANCE = 37.4632  # of the object
OBJECT_INDEX = 0.999982

ROWS = [  # radius (0 is flat), thickness, index
    (-765.87757, 6.1, 1.506235),  # 1
    (189.10818, 15.056, 0.999982),
    (-1924.23712, 14.8631, 1.506235),
    (-210.10849, 0.7, 0.999982),
    (-1771.07074, 12.9447, 1.506235),  # 5
    (-265.44452, 0.7944, 0.999982),
    (4429.34036, 57.0511, 1.506235),
    (-157.99293, 10.8676, 0.999982),
    (1697.66973, 44.3818, 1.506235),
    (-160.27202, 3.1174, 0.999982),  # 10
    (-270.20389, 6.1, 1.506235),
    (145.59587, 23.8094, 0.999982),
    (-216.22267, 6.1, 1.506235),
    (264.18566, 22.2709, 0.999982),
    (-154.67894, 6.1, 1.506235),  # 15
    (682.06879, 0.7398, 0.999982),
    (613.1463, 9.9262, 1.506235),
    (5830.30332, 11.7064, 0.999982),
    (-302.4601, 6.1037, 1.506235),
    (-1240.99707, 11.3919, 0.999982),  # 20
    (-304.61263, 14.0742, 1.506235),
    (-173.33791, 0.7386, 0.999982),
    (-18363.19083, 29.3863, 1.506235),
    (-186.22288, 0.7, 0.999982),
    (1172.01143, 16.5023, 1.506235),  # 25
    (-590.45415, 0.7, 0.999982),
    (157.32134, 37.1074, 1.506235),
    (6181.16889, 0.7, 0.999982),
    (146.43371, 14.3174, 1.506235),
    (202.92507, 50.3624, 0.999982),  # 30
    (-572.56205, 6.1, 1.506235),
    (121.14512, 30.5565, 0.999982),
    (-157.40409, 6.1, 1.506235),
    (256.95256, 32.8427, 0.999982),
    (-98.80342, 7.8212, 1.506235),  # 35
    (641.39965, 18.1478, 0.999982),
    (-308.76412, 25.1716, 1.506235),
    (-160.15183, 0.7198, 0.999982),
    (-1043.39436, 24.1973, 1.506235),
    (-240.97724, 0.7732, 0.999982),  # 40
    (1125.18771, 28.8421, 1.506235),
    (-430.47634, 7.0, 0.999982),
    (0.0, 0.0, 0.999982),
    (-3902.89359, 42.5513, 1.506235),
    (-230.34901, 0.7, 0.999982),  # 45
    (245.03767, 46.6321, 1.506235),
    (-1881.85244, 29.1602, 0.999982),
    (-267.61242, 10.0, 1.506235),
    (-375.94475, 6.6966, 0.999982),
    (-319.48578, 12.2841, 1.506235),  # 50
    (-264.8317, 0.7, 0.999982),
    (212.78046, 21.2016, 1.506235),
    (451.72928, 0.7, 0.999982),
    (124.48521, 34.0506, 1.506235),
    (347.71817, 14.6164, 0.999982),  # 55
    (-10967.28804, 15.6165, 1.506235),
    (347.69074, 0.7, 0.999982),
    (175.92874, 41.2004, 1.506235),
    (53.54834, 4.2189, 0.999982),
    (53.63724, 40.1656, 1.506235),  # 60
    (1252.6634, 3.3571, 0.999982),
    (0.0, 3.0, 1.506235),
    (0.0, 12.0, 0.999982),  # 63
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
