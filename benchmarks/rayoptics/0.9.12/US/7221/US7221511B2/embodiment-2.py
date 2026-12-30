"""Zoom lens, 19 elements, 1 to 11.4 mm, f/1.96 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d15, d25, d30, d36
    1: (0.167, 6.553, 1.356, 0.167, 0.711816),
    2: (4.299, 2.422, 0.67, 0.853, 0.710919),
    3: (6.094, 0.627, 1.155, 0.368, 0.711222),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    20: (-4761.976847, 0.0001926425693, -0.009403141148, -0.001819658098, 0.001591960279, -0.0002492869528, -0.003159250947, -0.001000678511, 0.001309205932, -0.0004894710944, 0.003188348085, 0.0005130459406, -0.001169084369, -0.00388128178, 0.002233433739, -0.0001449095307, 0.002555550014, -0.003020285959, 0.001021712323),
    29: (-0.6638237889, -0.0001894029014, -0.003108275312, -0.0004286976418, 0.0001101756684, 8.494042902e-05, 1.864956378e-05, -6.229156424e-06, -1.051164311e-05, -9.790889052e-06, -5.473045947e-06, -6.131882196e-06, -2.95625964e-06, -2.15292851e-06, 1.949483487e-06, 2.736684446e-06, 4.175378973e-06, 1.225204411e-06, -2.691358606e-06),
}  # fmt: skip


def rows(d7, d15, d25, d30, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (26.4727, 0.335, 1.855037),  # 1
        (10.2307, 1.424, 1.498457),
        (-1530.2308, 0.017, None),
        (10.2272, 1.03, 1.736002),
        (51.3339, 0.017, None),  # 5
        (8.0231, 0.791, 1.732256),
        (15.4617, d7, None),
        (16.3404, 0.134, 1.88814),
        (1.7742, 0.91, None),
        (-11.0784, 0.818, 1.858889),  # 10
        (-2.1135, 0.136, 1.819044),
        (4.7781, 0.017, None),
        (2.8282, 0.69, 1.538331),
        (1317.7836, 0.136, 1.88511),
        (31.1205, d15, None),  # 15
        (0.0, 0.55, None),
        (19.1275, 0.134, 1.521412),
        (3.1354, 0.449, 1.858327),
        (113.9195, 0.084, None),
        (65.5945, 0.268, 1.694165),  # 20
        (7.6878, 0.537, None),
        (5.4965, 0.831, 1.500601),
        (-2.7872, 0.142, None),
        (-10.0984, 0.134, 1.858745),
        (4.4091, d25, None),  # 25
        (-3.6873, 0.134, 1.604821),
        (5.4894, 0.537, 1.501772),
        (-3.4981, 0.017, None),
        (3.678, 0.58, 1.661556),
        (-6.1531, d30, None),  # 30
        (-14.0934, 0.134, 1.854952),
        (-31.5205, 0.223, 1.88814),
        (-13.0429, 0.084, None),
        (0.0, 4.017, 1.607181),
        (0.0, 0.845, 1.51825),  # 35
        (0.0, d36, None),  # 36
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
