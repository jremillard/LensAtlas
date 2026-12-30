"""Zoom lens, 7 elements, 6 to 24 mm, f/3.67 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.3  # no value depends on it

POSITIONS = {  # d3, d10, d12
    1: (19.41, 2.97, 4.65),
    2: (6.08, 5.45, 10.52),
    3: (0.4, 5.64, 20.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00012913, 1.65454e-05, -2.88882e-07, 1.63836e-09),
    2: (-2.394, 0.00010367, -2.06447e-05, 1.96386e-06, -3.52837e-08),
    3: (0.0, -0.000210704, 1.59927e-05, 1.31718e-07, -7.70252e-09),
    5: (-1.712, 0.00157142, -1.95305e-05, 5.49869e-06, -3.82174e-07),
    8: (6.225, 0.00333117, -7.5299e-05, 7.63477e-05, -7.48006e-06),
    11: (0.0, 0.000153327, -7.00482e-06, 9.89857e-07, -4.16068e-08),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-22.25, 0.7, 1.883),  # 1
        (9.755, 1.8, 1.94595),
        (20.342, d3, None),
        (0.0, -0.4, None),
        (5.106, 2.12, 1.8061),  # 5
        (13.632, 1.11, 1.84666),
        (4.258, 2.49, 1.58313),
        (9.232, 0.64, None),
        (0.0, 0.1, None),
        (0.0, d10, None),  # 10
        (-42.465, 1.8, 1.497),
        (-6.455, d12, None),
        (-12.262, 0.6, 1.497),
        (0.0, 0.1, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 18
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
print(json.dumps(out))
