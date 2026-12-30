"""Camera lens, 6 elements, 28.01 mm, f/3.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12
    1: (1e10, 2.923, 18.203557),
    2: (247.0, 3.085, 21.715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.4885e-05, -9.6042e-07, 4.6523e-09, -9.4267e-11),
    10: (0.0, 8.0998e-05, -1.7389e-06, 5.6148e-08, -5.0784e-10),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (11.1543, 1.707, 1.816),  # 1
        (13.9417, 0.399, None),
        (16.6384, 1.969, 1.804),
        (50.1939, 0.398, None),
        (24.7971, 0.894, 1.6727),  # 5
        (7.539, d6, None),
        (0.0, 0.999, None),
        (29.7771, 4.34, 1.7865),
        (-7.3084, 1.266, 1.53256),
        (22.6143, 0.703, None),  # 10
        (133.1529, 1.228, 1.56907),
        (-244.9912, d12, None),  # 12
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
