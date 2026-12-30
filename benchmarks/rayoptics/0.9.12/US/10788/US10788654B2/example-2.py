"""Projection zoom lens with an image inside, 23 elements, 1 to 1.8 mm, f/2 to 2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.05  # no value depends on it

POSITIONS = {  # d18, d20, d28, d30, d38, d41
    1: (11.18, 3.33, 9.01, 0.11, 2.77, 1.44),
    2: (11.22, 3.2, 4.27, 2.09, 1.63, 5.43),
    3: (11.38, 3.65, 1.27, 2.7, 0.11, 8.74),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.86521546, -0.008401433460758, 0.0363579480445, -0.009505334738592, -0.0007191126513198, 0.0007142469940398, -6.020044597994e-05, -2.483508221274e-05, 4.923005900237e-06, 2.986980886603e-07, -1.49389049474e-07, 4.809839275446e-09, 2.197188222084e-09, -1.933253237137e-10, -1.33099782525e-11, 2.220043725002e-12, -1.333062435438e-14, -8.992681869239e-15, 3.523284749764e-16),
    2: (-0.686099814, -0.003003098334035, 0.02105318578887, -0.001107736187289, -0.002295593060806, 0.0004407987954941, 7.121121593496e-05, -2.247319306588e-05, -1.556881829174e-06, 7.638000071253e-07, 6.956781218721e-09, -1.521886940299e-08, 2.25674059027e-10, 2.082276502129e-10, -7.69539351776e-12, -1.566487868514e-12, 7.869820554035e-14, 5.759935199069e-15, -3.595094893134e-16),
    17: (0.0, 0.0006482820386726, 0.0008151594834961, 0.001350161903432, 0.0002488102341535, -0.0006315085715986, 3.69170359197e-05, 0.0001542927183606, -3.300924717795e-05, -1.637554434555e-05, 4.747771030448e-06, 1.088611133476e-06, -3.676645934796e-07, -4.685736959315e-08, 1.707098764412e-08, 1.191839334383e-09, -4.465599402503e-10, -1.331286164559e-11, 5.007243319333e-12),
    18: (0.0, 0.001863528890342, -0.001387023226099, 0.007738958092922, -0.005220445065354, 0.001214535639146, 0.000770732845295, -0.0006673798610487, 9.897235964114e-05, 8.657934625022e-05, -3.807239128195e-05, -1.19345768065e-06, 3.653378278016e-06, -5.110166290618e-07, -1.254452469622e-07, 3.582200891663e-08, -6.556047307629e-11, -7.154609866379e-10, 5.80678658775e-11),
}  # fmt: skip


def rows(d18, d20, d28, d30, d38, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-3.4278, 0.9049, 1.53158),  # 1
        (-5.7024, 0.8791, None),
        (15.6682, 0.2994, 1.804),
        (3.9734, 2.1551, None),
        (-62.1949, 0.2994, 1.62299),  # 5
        (4.9028, 1.1637, None),
        (-23.6297, 2.2176, 1.80518),
        (-9.1027, 6.6826, None),
        (-24.8406, 0.987, 1.80809),
        (-7.9452, 0.1505, None),  # 10
        (13.1756, 2.6612, 1.43875),
        (-6.0256, 0.2462, 1.59551),
        (-10.4214, 0.1696, None),
        (37.1061, 0.2439, 1.84666),
        (5.1644, 2.8639, 1.497),  # 15
        (-10.0525, 0.8511, None),
        (-5.9112, 0.8476, 1.51007),
        (-4.5646, d18, None),
        (8.5299, 3.482, 1.804),
        (15.2478, d20, None),  # 20
        (-12.6763, 0.3549, 1.56732),
        (10.7676, 2.0605, None),
        (-19.9811, 2.0944, 1.6668),
        (-7.3928, 0.0444, None),
        (7.7933, 2.8233, 1.79952),  # 25
        (60.5292, 0.3865, None),
        (-95.9014, 0.3327, 1.60311),
        (7.1833, d28, None),
        (26.7269, 0.6715, 1.788),
        (-27.9794, d30, None),  # 30
        (5.582, 1.1575, 1.804),
        (-14.8685, 0.2241, 1.6398),
        (4.041, 2.2483, None),
        (0.0, 0.6653, None),
        (-3.8473, 0.2218, 1.85478),  # 35
        (-40.4076, 0.0444, None),
        (222.608, 0.9786, 1.497),
        (-4.2341, d38, None),
        (13.7253, 1.7116, 1.43875),
        (-5.1881, 0.5422, 1.7859),  # 40
        (-7.812, d41, None),
        (12.0137, 1.6542, 1.89286),
        (-142.0376, 2.2178, None),
        (0.0, 5.5446, 1.51633),
        (0.0, 0.1109, None),  # 45
        (0.0, 0.6654, 1.48749),
        (0.0, 0.0318, None),  # 47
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
