"""Zoom lens, 9 elements, 6.62 to 45.48 mm, f/3.04 to 4.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16
    1: (0.52, 11.72, 4.3, 4.71),
    2: (5.81, 6.73, 11.42, 4.08),
    3: (10.65, 0.91, 15.43, 3.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.72873e-05, 1.00905e-08, -1.35814e-09, 1.33056e-11),
    4: (0.0, 0.000252626, -1.14136e-06, 1.04373e-07, -2.35489e-09),
    5: (0.0, 0.000122053, 7.13556e-06, 1.70641e-07, 0.0),
    10: (-2.533, 0.000631518, -5.74248e-07, -6.32104e-06, 0.0),
    11: (0.0, 0.0, 0.0, -6.29881e-06, 5.97918e-08),
    15: (0.0, -3.54293e-05, 5.1993e-06, -1.74258e-07, 1.54906e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (19.646, 0.8, 1.94595),  # 1
        (13.881, 3.7, 1.7432),
        (-90.27, d3, None),
        (-33.942, 0.9, 1.83481),
        (12.719, 1.98, None),  # 5
        (-12.262, 0.61, 1.883),
        (12.142, 2.05, 1.94595),
        (-150.0, d8, None),
        (0.0, 0.3, None),
        (5.763, 2.0, 1.58313),  # 10
        (-15.446, 0.15, None),
        (8.65, 2.1, 1.6968),
        (-32.978, 0.4, 1.68893),
        (3.627, d14, None),
        (45.965, 2.25, 1.58313),  # 15
        (-12.05, d16, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
