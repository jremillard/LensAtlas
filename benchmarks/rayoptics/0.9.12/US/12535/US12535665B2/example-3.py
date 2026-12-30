"""Projection zoom lens with intermediate picture, 7 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 41
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d9, d11, d13, d15, d21, d26, d52
    1: (0.5, 33.08, 54.68, 0.5, 32.82, 2.09, 0.73, 1.0179),
    2: (16.06, 4.61, 17.14, 21.4, 32.75, 24.0, 8.44, 1.0179),
    3: (33.49, 2.71, 7.28, 14.97, 17.3, 38.64, 10.0, 1.0179),
    4: (45.11, 2.12, 13.93, 3.47, 0.5, 47.62, 11.63, 1.0179),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8
    8: (0.0, 5.450003e-06, 4.392814e-08, -4.684611e-08, 2.098899e-09, -2.552139e-11),
    9: (0.0, 7.376274e-08, -3.007235e-07, -1.359937e-08, 2.403723e-10, 1.760659e-11),
}  # fmt: skip


def rows(d5, d9, d11, d13, d15, d21, d26, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (85.2585, 2.5, 1.84666),  # 1
        (56.0347, 14.1242, 1.618),
        (223.5799, 0.2, None),
        (58.0583, 6.561, 1.83481),
        (96.3039, d5, None),  # 5
        (90.9179, 1.5009, 1.8707),
        (21.2937, 12.5459, None),
        (-73.5026, 1.2, 1.7645),
        (38.1789, d9, None),
        (54.4854, 4.548, 1.744),  # 10
        (1699.4154, d11, None),
        (-37.2267, 1.7663, 1.84666),
        (-43.3484, d13, None),
        (1432.0173, 4.1617, 1.80809),
        (-69.1587, d15, None),  # 15
        (96.2804, 8.9228, 1.53775),
        (-31.3615, 2.6363, 1.58144),
        (-84.8862, 0.1991, None),
        (68.2174, 1.2007, 1.7725),
        (33.4208, 7.2758, 1.497),  # 20
        (-258.5836, d21, None),
        (-103.8693, 1.2006, 1.84666),
        (51.6471, 11.2368, None),
        (275.7723, 10.6465, 1.618),
        (-28.5714, 1.3006, 1.84666),  # 25
        (-72.9126, d26, None),
        (375.4225, 5.5753, 1.72916),
        (-90.2535, 0.1999, None),
        (50.7825, 5.3357, 1.755),
        (126.7048, 74.9991, None),  # 30
        (-27.9442, 1.2004, 1.53172),
        (50.2263, 2.8158, None),
        (322.8223, 5.6397, 1.83481),
        (-34.0694, 7.6376, None),
        (26.4833, 7.9177, 1.52841),  # 35
        (-76.2622, 1.7225, None),
        (21.0715, 6.1411, 1.52841),
        (-67.5506, 0.1535, None),
        (-58.3464, 3.5576, 1.60342),
        (12.3943, 8.5676, None),  # 40
        (0.0, 2.7373, None),
        (-11.6662, 5.7551, 1.7495),
        (80.528, 0.101, None),
        (91.6762, 5.2326, 1.53775),
        (-18.3033, 0.2007, None),  # 45
        (72.5344, 5.3813, 1.497),
        (-26.7393, 27.2503, None),
        (58.8989, 3.9002, 1.85896),
        (2380.3219, 12.34, None),
        (0.0, 23.0, 1.51633),  # 50
        (0.0, 3.0, 1.48749),
        (0.0, d52, None),  # 52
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["image_4"] = focus(lens)
print(json.dumps(out))
