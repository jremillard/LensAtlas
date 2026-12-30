"""Projection lens, 8 elements, 11.061 mm, f/2.011. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.55  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (1.09448, -0.000878634, 0.00100159, -0.000105886, 3.06988e-06, 1.55509e-07, -3.86698e-09, -4.95579e-10, -6.53534e-12, 5.54636e-13, 6.91541e-14, 4.16933e-15, -1.51364e-16, -1.32836e-17, -5.2977e-19, 8.92389e-21, -1.68839e-21, 4.58578e-22, -1.46956e-23),
    2: (-100.0, -0.00120376, 0.00170343, -0.000243171, 1.62609e-05, 2.28363e-07, -7.88741e-08, -2.09364e-09, 2.87495e-10, 2.78596e-11, 1.83829e-12, -1.77922e-13, -2.96733e-14, -2.32779e-16, 6.11188e-17, 2.46593e-17, -5.88329e-19, -1.39215e-19, 6.13128e-21),
    14: (0.0, 0.0, -2.18999e-05, 0.0, 7.0329e-08, 0.0, -1.49424e-10, 0.0, -4.06354e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 2.39426e-05, 0.0, 2.26359e-08, 0.0, 7.38394e-11, 0.0, -7.55428e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-24.6, 3.412, 1.5365),  # 1
    (33.26, 4.94, None),
    (62.59, 1.5, 1.4875),
    (18.74, 19.922, None),
    (42.22, 3.09, 1.834),  # 5
    (-46.68, 0.50041, None),
    (0.0, 12.19, None),
    (-307.14, 1.0, 1.5955),
    (15.05, 8.0, 1.497),
    (-12.26, 1.2, 1.7552),  # 10
    (-49.05, 0.2, None),
    (-59.52, 2.385, 1.4875),
    (-39.24, 0.2, None),
    (40.24, 6.461, 1.5365),
    (-20.04, 0.20019, None),  # 15
    (0.0, 23.925, 1.5168),
    (0.0, 5.00318, None),
    (0.0, -0.003, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 15, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
print(json.dumps(out))
