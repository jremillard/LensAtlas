"""Zoom lens, 17 elements, 16.48 to 33.94 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (27.092, 2.0, 9.24, 4.528, 18.06664),
    2: (8.876, 6.293, 4.947, 17.433, 18.055043),
    3: (0.5, 9.74, 1.5, 29.874, 18.062464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 7.90218e-06, -3.67128e-09, 1.11425e-12, -3.22487e-16),
    2: (-0.9094, -1.10492e-05, 4.187e-08, -2.82799e-11, 8.48422e-14),
    4: (0.0, 2.06544e-05, 1.14896e-09, -9.32488e-11, 1.06908e-13),
    9: (0.0, -5.99537e-06, -8.64207e-09, 0.0, 0.0),
    14: (0.0, -5.24252e-06, 3.78138e-09, -1.26184e-11, -1.01048e-14),
    25: (0.0, 5.70046e-06, -3.5452e-09, 1.13461e-11, -1.2987e-13),
    29: (0.0, 2.14047e-06, -2.58918e-09, 4.54444e-11, -7.04486e-14),
    30: (0.0, 5.01764e-06, -9.55833e-09, 5.69307e-11, -7.79067e-14),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (193.58721, 2.0, 1.8208),  # 1
        (20.02145, 6.905, None),
        (90.01817, 2.0, 1.90043),
        (27.89307, 9.933, None),
        (-41.38646, 2.0, 1.49782),  # 5
        (388.04959, 0.15, None),
        (63.7812, 5.582, 2.001),
        (-140.47475, d8, None),
        (34.11887, 7.683, 1.58313),
        (-23.19093, 1.5, 1.65844),  # 10
        (-43.34847, 0.15, None),
        (-133.64479, 1.5, 1.51742),
        (43.43678, 7.348, None),
        (43.27875, 1.5, 1.79504),
        (26.75575, 9.166, 1.48749),  # 15
        (-21.47016, 1.5, 1.68893),
        (-29.83058, d17, None),
        (0.0, 4.0, None),
        (-117.95737, 1.5, 1.744),
        (20.54277, 3.285, 1.80244),  # 20
        (54.89929, 1.0, None),
        (0.0, d22, None),
        (32.72024, 9.645, 1.49782),
        (-23.86366, 1.5, 1.88202),
        (-34.86203, 0.15, None),  # 25
        (69.6243, 1.5, 1.90043),
        (18.05008, 9.02, 1.49782),
        (104.94552, d28, None),
        (-135.0, 4.71, 1.7725),
        (-48.92153, d30, None),  # 30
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
