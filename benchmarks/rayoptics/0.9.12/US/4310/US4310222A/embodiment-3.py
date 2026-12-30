"""Retrofocus wide-angle lens, 15 elements, 14.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.452e-06, 2.539e-09, -1.049e-11, 2.118e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (41.022, 3.1, 1.6968),  # 1
    (25.486, 11.61, None),
    (59.586, 5.8, 1.60311),
    (53.247, 0.15, None),
    (31.755, 1.7, 1.6968),  # 5
    (16.408, 5.63, None),
    (32.689, 1.3, 1.7725),
    (16.569, 5.98, None),
    (327.3, 1.5, 1.6968),
    (13.739, 10.42, 1.60342),  # 10
    (-62.67, 2.2, None),
    (0.0, 1.8, 1.51633),
    (0.0, 0.8, None),
    (50.943, 6.24, 1.51118),
    (-12.241, 1.0, 1.6968),  # 15
    (-14.812, 1.14, None),
    (-13.815, 0.9, 1.7725),
    (-26.056, 1.7, None),
    (122.96, 9.74, 1.69895),
    (-17.987, 2.15, 1.59551),  # 20
    (56.343, 0.68, None),
    (-160.37, 0.8, 1.92286),
    (28.576, 4.77, 1.48749),
    (-17.792, 0.15, None),
    (219.82, 2.75, 1.7725),  # 25
    (-42.458, 36.3, None),  # 26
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
