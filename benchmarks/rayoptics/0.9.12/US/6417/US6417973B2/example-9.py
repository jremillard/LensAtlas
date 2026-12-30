"""Zoom lens, 8 elements, 5.099 to 14.91 mm, f/2.67 to 4.524. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d13, d15, d20
    1: (11.75854, 3.55591, 1.0, 1.202422),
    2: (4.46115, 4.48388, 3.41211, 1.208377),
    3: (1.5, 14.0443, 1.0, 1.201546),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.0012756, 8.5469e-05, -2.1534e-05),
    12: (0.0, 0.00091402, -0.00034104, 7.3193e-05),
}  # fmt: skip


def rows(d7, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (11.7272, 1.7, 1.741),  # 1
        (25.6361, 0.2, None),
        (10.1939, 0.7, 1.834),
        (3.9946, 2.6, None),
        (-13.0723, 0.7, 1.51633),  # 5
        (4.584, 2.4, 1.801),
        (18.7848, d7, None),
        (0.0, 0.8, None),
        (3.4629, 1.9988, 1.8061),
        (9.4, 0.5, 1.84666),  # 10
        (2.6853, 1.0, None),
        (6.7541, 1.5384, 1.6935),
        (-20.9589, d13, None),
        (92.5426, 1.7, 1.48749),
        (-17.7158, d15, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d20, None),  # 20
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
