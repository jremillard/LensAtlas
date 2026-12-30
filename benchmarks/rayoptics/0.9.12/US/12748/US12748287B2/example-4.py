"""Wide-angle lens, 7 elements, 8.41 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.55233e-06, -1.20848e-08, -1.08467e-10, 0.0),
    2: (0.0, -1.16368e-05, -1.86912e-08, -1.12917e-09, 0.0),
    3: (-14.1073, 0.00119583, -1.95674e-05, 1.68752e-07, -8.13412e-10),
    4: (7.60927, 0.000263081, 6.13058e-05, -1.94984e-06, 1.16964e-08),
    5: (0.0290553, -0.00260931, 0.000135053, -3.52506e-06, 0.0),
    6: (6.35254, -4.50061e-05, 2.29636e-05, 1.17117e-06, -9.77895e-08),
    9: (-12.9476, 0.000670861, -7.38222e-05, 2.38318e-06, -1.42404e-07),
    10: (-38.1471, -0.00202368, 2.70207e-05, 2.02868e-06, -1.87053e-07),
    11: (-3.71165, -0.00437425, 0.000529985, -2.10773e-05, 2.8204e-07),
    12: (-1.75018, 0.000854845, 4.01604e-05, -6.75414e-07, -1.44633e-08),
    13: (0.0, 0.000367917, -2.03864e-05, -1.19285e-06, 2.44324e-08),
    14: (0.0, 0.000964279, 6.10981e-05, -3.70667e-06, 5.73442e-08),
    15: (-2.12376, -0.000209197, -4.43678e-05, 1.04209e-06, -7.1035e-09),
    16: (-1.60337, -0.00175759, 1.67829e-05, 4.06969e-08, -1.19228e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.523, 0.9, 1.53504),  # 1
    (27.071, 2.16, None),
    (-9.038, 0.9, 1.53504),
    (20.238, 1.89, None),
    (4.85, 1.74, 1.5665),  # 5
    (11.149, 2.82, None),
    (0.0, 1.09, None),
    (0.0, 1.34, None),
    (11.402, 2.87, 1.53504),
    (-14.044, 1.28, None),  # 10
    (-3.237, 0.9, 1.6707),
    (-6.923, 0.25, None),
    (38.368, 2.84, 1.53504),
    (-6.796, 0.3, None),
    (3.419, 1.5, 1.53504),  # 15
    (3.263, 5.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 1.0, None),  # 18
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[15:-1])
print(json.dumps(out))
