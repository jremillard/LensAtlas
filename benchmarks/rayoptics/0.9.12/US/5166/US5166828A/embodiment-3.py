"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (4.779, 13.561, 7.480754),
    2: (11.335, 7.005, 26.149243),
    3: (15.876, 2.464, 55.704154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.4771e-05, 1.0616e-07, 1.5501e-08, -1.8456e-10),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (19.816, 1.1, 1.834),  # 1
        (16.008, 0.5, None),
        (14.161, 2.56, 1.48749),
        (30.387, d4, None),
        (0.0, 2.0, None),  # 5
        (-15.345, 0.86, 1.6516),
        (-78.019, 0.15, None),
        (15.513, 3.25, 1.6727),
        (16.02, 1.05, None),
        (103.135, 1.89, 1.60311),  # 10
        (-41.578, 0.2, None),
        (50.563, 1.0, 1.7552),
        (20.015, 4.17, 1.6516),
        (-20.641, d14, None),
        (-22.561, 2.37, 1.84666),  # 15
        (-17.246, 0.15, None),
        (-21.615, 1.51, 1.6516),
        (-540.923, 2.44, None),
        (-33.431, 1.76, 1.6516),
        (676.266, d20, None),  # 20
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
