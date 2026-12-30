"""Zoom lens, 10 elements, 1 to 2.83 mm, f/3.77 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d23
    1: (0.0767, 0.879, 0.9999, 0.2309, 0.318524),
    2: (0.5401, 0.4156, 0.6574, 0.5734, 0.318545),
    3: (0.8798, 0.076, 0.3029, 0.9279, 0.318895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.0278342, 0.0977047, -0.446409, 0.633757),
    6: (0.0, 0.0116633, 0.108727, -0.509389, 0.758994),
    12: (0.0, -0.00011012, -0.74614, 4.74398, -10.5679),
    13: (0.0, 0.0708374, -0.794034, 5.05537, -11.4476),
    15: (0.0, -0.0274041, -0.106751, 1.10198, -2.367),
}  # fmt: skip


def rows(d6, d11, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (5.2491, 0.092, 1.92286),  # 1
        (1.2595, 0.205, None),
        (0.0, 1.026, 1.83481),
        (0.0, 0.044, None),
        (1.8659, 0.323, 1.76802),  # 5
        (-2.3926, d6, None),
        (26.5389, 0.073, 1.883),
        (1.0997, 0.133, None),
        (-1.5542, 0.066, 1.8042),
        (1.1627, 0.147, 1.92286),  # 10
        (6.73, d11, None),
        (1.8578, 0.223, 1.76802),
        (-3.7822, 0.135, None),
        (0.0, d14, None),
        (1.6721, 0.327, 1.58313),  # 15
        (-0.827, 0.073, 1.90366),
        (-1.5102, d17, None),
        (3.0791, 0.073, 1.84666),
        (0.8358, 0.271, None),
        (1.3196, 0.324, 1.48749),  # 20
        (0.0, 0.95, None),
        (0.0, 0.126, 1.5168),
        (0.0, d23, None),  # 23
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
