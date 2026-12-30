"""Zoom lens, 10 elements, 28.8 to 58.6 mm, f/4.1 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.6237, 3.727121),
    2: (6.2244, 15.339764),
    3: (1.8177, 34.620848),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.287e-06, 8.718e-08, -6.13e-10, 1.132e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.706, 3.3, 1.7481),  # 1
        (31.963, 3.0, None),
        (-32.819, 2.0, 1.84042),
        (11.367, 8.6, 1.57501),
        (-39.26, 0.6, None),  # 5
        (24.508, 2.4, 1.6968),
        (0.0, 0.5, None),
        (0.0, 3.6, 1.51835),
        (-12.156, 1.7, 1.86074),
        (-17.739, 2.13, None),  # 10
        (0.0, 1.2, 1.75692),
        (-104.455, d12, None),
        (-19.677, 3.3, 1.80218),
        (-14.016, 2.5, None),
        (-12.984, 1.4, 1.80384),  # 15
        (-18.925, 2.8, None),
        (-12.6, 1.3, 1.62041),
        (-87.211, d18, None),  # 18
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
