"""Camera lens, 8 elements, 40 mm, f/3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d12
    1: (1e10, 11.9639, 1.2),
    2: (88.55, 11.6564, 17.1344),
    3: (48.709, 11.4549, 33.1268),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.4363, -1.4167e-05, -7.2437e-08, -2.7986e-10, -1.5967e-12),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-63.9517, 0.9, 1.52249),  # 1
        (17.5347, 3.31, None),
        (160.2107, 2.73, 1.744),
        (-42.212, d4, None),
        (35.407, 5.0, 1.744),  # 5
        (-39.1498, 4.18, None),
        (-210.2646, 2.25, 1.48749),
        (-20.8349, 0.9, 1.74077),
        (26.6445, 3.6, None),
        (0.0, 1.65, None),  # 10
        (438.8641, 3.71, 1.744),
        (-26.0822, d12, None),
        (-107.1341, 0.9, 1.51823),
        (38.3363, 0.74, None),
        (108.9497, 2.86, 1.744),  # 15
        (-83.7148, 39.57884, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
