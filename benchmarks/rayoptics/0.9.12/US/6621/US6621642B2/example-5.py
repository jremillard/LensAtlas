"""Zoom lens, 5 elements, 4 to 7.6 mm, f/2.33 to 3.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (9.395, 2.61, 1.655793),
    2: (3.158, 6.724, 1.659881),
    3: (0.8, 11.204, 1.665325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0028324, -0.00014462, 5.9416e-06, -1.2027e-07),
    3: (0.0, -0.00039633, 6.7696e-05, -3.9694e-06, 3.1518e-07),
    8: (0.0, 0.0033928, -5.397e-05, 0.00012971, -1.4008e-05),
    10: (0.0, 0.0024389, -0.00026132, 3.1874e-05, -1.6323e-06),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-9.955, 1.0, 1.522),  # 1
        (3.882, 1.783, None),
        (7.244, 1.223, 1.84506),
        (14.492, d4, None),
        (0.0, 0.2, None),  # 5
        (4.804, 3.998, 1.7545),
        (-6.783, 1.301, 1.84506),
        (23.12, d8, None),
        (-93.799, 2.187, 1.522),
        (-7.186, 0.649, None),  # 10
        (0.0, 2.0, 1.5168),
        (0.0, d12, None),  # 12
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
