"""Zoom lens, 19 elements, 8 to 52.5 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d8, d16, d22, d27, d34
    1: (0.83708, 15.95351, 1.54283, 8.83053, 25.88278),
    2: (26.82256, 0.465, 17.03134, 1.84893, 32.86437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 2.615e-05, 3.7392e-08, -4.5615e-10, 6.6466e-12),
    29: (0.0, -2.2731e-06, 7.1732e-09, 8.0831e-10, -6.4452e-12),
}  # fmt: skip


def rows(d8, d16, d22, d27, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, None),  # 1
        (0.0, 2.5, 1.5168),
        (0.0, 1.2, None),
        (77.0938, 1.5, 1.860741),
        (43.2588, 8.2, 1.64),  # 5
        (-593.146, 0.1, None),
        (37.9264, 5.2092, 1.748099),
        (87.3198, d8, None),
        (40.9413, 1.2, 1.840421),
        (10.9488, 6.3054, None),  # 10
        (-13.6115, 1.0107, 1.840421),
        (442.1861, 1.837, 1.69895),
        (-17.8652, 0.7754, None),
        (-11.4552, 1.3317, 1.840421),
        (72.7457, 2.0757, 1.74),  # 15
        (-19.5184, d16, None),
        (0.0, 3.0, None),
        (29.2483, 3.0289, 1.48749),
        (-9.6805, 1.0, 1.772789),
        (-18.4595, 0.1, None),  # 20
        (-48.0813, 2.103, 1.48749),
        (-21.6423, d22, None),
        (-39.6851, 1.0, 1.748099),
        (21.2904, 0.1, None),
        (22.1376, 3.7124, 1.6727),  # 25
        (-14.5738, 1.0, 1.713),
        (-278.6524, d27, None),
        (-888.0202, 2.4857, 1.51835),
        (-29.8742, 0.1, None),
        (235.1578, 1.0, 1.860741),  # 30
        (17.8846, 4.0276, 1.48749),
        (-40.9855, 0.4788, None),
        (20.0878, 3.1541, 1.48749),
        (-63.837, d34, None),  # 34
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[3:8], first=4))
out["fg2"] = focal_length(build(table[8:16], first=9))
out["fg3"] = focal_length(build(table[16:22], first=17))
out["fg4"] = focal_length(build(table[22:27], first=23))
out["fg5"] = focal_length(build(table[27:34], first=28))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
