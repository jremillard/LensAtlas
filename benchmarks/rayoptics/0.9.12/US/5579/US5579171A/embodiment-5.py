"""Zoom lens, 14 elements, 36 to 103 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d22, d28
    1: (2.2259, 14.4025, 3.0662, 41.084643),
    2: (23.2943, 2.0142, 1.1565, 59.099911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.962e-06, -8.283e-08, 4.416e-10, -1.612e-12),
}  # fmt: skip


def rows(d7, d15, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.52216),  # 1
        (0.0, 0.8, None),
        (110.4865, 1.5, 1.860741),
        (57.284, 8.0, 1.518601),
        (-131.9844, 0.1, None),  # 5
        (33.7652, 3.8, 1.651599),
        (56.511, d7, None),
        (52.5915, 0.03, 1.49712),
        (53.989, 1.47, 1.670249),
        (12.7492, 5.1, None),  # 10
        (-25.4131, 1.1, 1.748099),
        (33.344, 2.3, 1.860741),
        (165.5122, 0.1, None),
        (26.8066, 1.9, 1.804581),
        (49.1895, d15, None),  # 15
        (0.0, 1.0, None),
        (47.9463, 3.5, 1.518601),
        (-40.6059, 0.1, None),
        (20.877, 6.2, 1.50137),
        (-21.796, 3.0, 1.80384),  # 20
        (64.2939, 5.6, None),
        (0.0, d22, None),
        (-2621.4777, 4.5, 1.65844),
        (-23.2791, 0.1, None),
        (77.4828, 3.3, 1.622801),  # 25
        (-53.6723, 2.4, None),
        (-19.2976, 1.2, 1.79631),
        (-219.1863, d28, None),  # 28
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
print(json.dumps(out))
