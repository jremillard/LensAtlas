"""Zoom lens, 9 elements, 6.6 to 44.28 mm, f/3.3 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19
    1: (0.6, 14.58, 3.24, 5.06),
    2: (7.21, 8.31, 9.96, 4.45),
    3: (13.71, 1.68, 13.47, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.91766e-05, -1.77968e-08, -6.65444e-10, 4.31894e-12),
    5: (0.0, 8.38673e-05, 5.42081e-06, -7.08744e-08, 1.98215e-10),
    6: (0.0, -0.000201234, 7.58799e-06, -1.78418e-08, 1.68048e-09),
    12: (0.0, -0.000398391, 6.4748e-07, -1.71049e-06, 2.44901e-07),
    13: (0.0, 0.000722162, 1.82097e-05, -3.19628e-06, 4.88986e-07),
    18: (0.0, 0.000156725, 9.81895e-06, -3.64558e-07, 5.59353e-09),
}  # fmt: skip


def rows(d4, d10, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (500.207, 0.8, 2.0017),  # 1
        (45.739, 0.1, None),
        (19.596, 3.46, 1.6935),
        (-34.537, d4, None),
        (-17.59, 0.8, 1.83481),  # 5
        (10.463, 0.88, None),
        (14.61, 1.95, 1.94595),
        (-82.373, 0.4, None),
        (-21.383, 0.79, 1.883),
        (28.821, d10, None),  # 10
        (0.0, 0.1, None),
        (5.254, 2.45, 1.59201),
        (-29.571, 0.1, None),
        (0.0, 0.0, None),
        (4.791, 1.28, 1.48749),  # 15
        (6.925, 0.8, 2.00069),
        (3.21, d17, None),
        (37.416, 1.9, 1.7433),
        (-22.377, d19, None),
        (0.0, 0.4, 1.54771),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 23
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
