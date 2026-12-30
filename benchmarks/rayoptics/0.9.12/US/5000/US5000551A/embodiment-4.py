"""Zoom lens, 13 elements, 36.0362 to 103.0141 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d18, d24
    1: (1.7713, 14.484, 9.1067, 41.2895),
    2: (12.6171, 8.3965, 7.7378, 51.0141),
    3: (23.3266, 2.3855, 7.3778, 59.0757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.862e-06, -8.809e-08, 7.091e-10, -2.741e-12),
}  # fmt: skip


def rows(d6, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (99.956, 1.5, 1.86074),  # 1
        (54.213, 0.5, None),
        (53.257, 7.3, 1.5186),
        (-134.947, 0.1, None),
        (33.368, 3.8, 1.6968),  # 5
        (50.215, d6, None),
        (74.98, 1.5, 1.6968),
        (12.95, 5.1, None),
        (-24.122, 1.2, 1.6968),
        (116.302, 0.2, None),  # 10
        (29.623, 3.3, 1.80458),
        (-79.429, 1.2, 1.84042),
        (162.147, d13, None),
        (42.225, 3.5, 1.5168),
        (-42.225, 0.1, None),  # 15
        (21.79, 6.2, 1.50137),
        (-21.79, 3.0, 1.80384),
        (66.364, d18, None),
        (1646.746, 4.5, 1.6172),
        (-23.205, 0.1, None),  # 20
        (61.237, 3.3, 1.6516),
        (-61.237, 2.4, None),
        (-20.217, 1.2, 1.79631),
        (-1314.012, d24, None),  # 24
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
