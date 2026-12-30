"""Immersion lithography system with 6 mirrors, 5:1, NA 1.2, seventh example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.306  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 63.0159  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -6.286e-08, 2.01003e-12, -1.86171e-16, 4.72866e-21, 4.25382e-26, -8.36739e-30),
    9: (0.0, 5.30847e-09, 2.32487e-13, -9.96057e-18, 1.35214e-21, -9.28498e-26, 2.73795e-30),
    10: (0.0, -1.46917e-08, 2.39879e-13, 1.88016e-18, -1.0867e-22, 1.55922e-27, -1.05341e-32),
    13: (0.0, 2.25661e-09, 8.15504e-13, -1.75777e-16, 1.6472e-20, -2.44697e-24, 2.57932e-28),
    18: (0.0, 7.76937e-08, -8.42991e-12, 3.25677e-16, 8.77802e-23, -2.71916e-25, -2.2523e-30),
    23: (0.0, 1.83201e-07, -2.17156e-11, 1.87637e-15, -2.53394e-19, 1.70711e-23, -1.55669e-27),
    26: (0.0, 3.50299e-09, -5.60629e-12, -2.85922e-18, 2.57458e-20, -2.26908e-24, 3.14291e-29),
    27: (0.0, -1.73728e-08, 2.07225e-13, -7.8804e-18, 2.9986e-22, -9.28797e-27, 3.18623e-31),
    43: (0.0, 4.54024e-08, -8.98172e-13, 6.42893e-17, 5.94025e-22, -6.11068e-26, 4.37709e-30),
    45: (0.0, 2.17665e-07, 2.75156e-11, 1.89892e-15, 3.4596e-19, 7.2396e-23, -1.19099e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.0, 1.5603261),  # 1
    (0.0, 11.6805, None),
    (-2234.138, 30.7011, 1.5603261),
    (-244.82575, 1.0, None),
    (520.72375, 50.6283, 1.5603261),  # 5
    (-283.00136, 1.0, None),
    (455.76731, 37.0794, 1.5603261),
    (-509.2384, 143.7025, None),
    (-517.920033, -123.7025, "mirror"),
    (15748.031, 394.298, "mirror"),  # 10
    (-398.57468, -201.7192, "mirror"),
    (-485.11237, 157.8027, "mirror"),
    (-1026.483, -206.6789, "mirror"),
    (329.37813, 221.6789, "mirror"),
    (411.95851, 28.1592, 1.5603261),  # 15
    (-3890.38387, 1.1778, None),
    (141.65647, 33.487, 1.5603261),
    (219.9978, 1.0, None),
    (216.0957, 28.6534, 1.5603261),
    (461.77835, 1.0, None),  # 20
    (202.12479, 20.2182, 1.5603261),
    (117.79321, 2.6054, None),
    (128.0, 20.0, 1.5603261),
    (98.31887, 51.9992, None),
    (-251.39135, 35.2622, 1.5603261),  # 25
    (157.185746, 89.1855, None),
    (6596.306, 42.0591, 1.5603261),
    (-303.33648, 2.1164, None),
    (606.18864, 28.5148, 1.5603261),
    (488.85229, 11.9006, None),  # 30
    (811.0926, 45.2273, 1.5603261),
    (-813.38538, 1.0, None),
    (1012.41934, 42.1336, 1.5603261),
    (-973.6483, 21.5611, None),
    (-32382.9741, 29.5159, 1.5603261),  # 35
    (-1075.05682, 1.0, None),
    (0.0, 6.3302, None),
    (371.59007, 56.0505, 1.5603261),
    (-4689.87645, 9.3746, None),
    (204.82419, 53.7618, 1.5603261),  # 40
    (494.59116, 1.0, None),
    (125.95227, 57.4813, 1.5603261),
    (267.029827, 1.0101, None),
    (92.58526, 43.4772, 1.5603261),
    (106.990777, 1.036, None),  # 45
    (85.28679, 42.2466, 1.5603261),
    (0.0, 1.0, 1.43664),  # 47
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
