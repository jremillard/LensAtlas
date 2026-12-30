"""Wide-angle lens, 11 elements, 18.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d8, d13
    1: (1e10, 11.008, 5.129),
    2: (162.54, 11.88, 4.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, 2.062e-05, -1.995e-08, 2.183e-11, -1.578e-12),
    20: (0.0, 4.094e-05, 1.944e-07, -5.076e-11, 0.0),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (29.837, 1.3, 1.7725),  # 1
        (15.535, 5.71, None),
        (29.104, 2.0, 1.804),
        (13.057, 4.791, None),
        (36.364, 3.365, 1.64769),  # 5
        (858.474, 0.2, None),
        (60.861, 1.3, 1.72916),
        (16.808, d8, None),
        (29.511, 7.0, 1.62004),
        (-30.656, 1.5, 1.804),  # 10
        (154.715, 0.2, None),
        (24.439, 5.0, 1.51742),
        (-43.006, d13, None),
        (37.763, 4.507, 1.48749),
        (-16.566, 1.4, 1.84666),  # 15
        (-38.135, 4.298, None),
        (-313.64, 1.3, 1.834),
        (23.702, 0.157, None),
        (26.234, 3.434, 1.58636),
        (-42.308, 36.399402, None),  # 20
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
print(json.dumps(out))
