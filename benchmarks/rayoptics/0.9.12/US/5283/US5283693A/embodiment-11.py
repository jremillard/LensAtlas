"""Zoom lens, 5 elements, 39 to 78 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (25.768, 53.737938),
    2: (12.726, 68.576913),
    3: (3.5, 89.570186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.7314e-05, -1.1099e-07, 1.2451e-09, -7.2864e-12, 2.6533e-14),
    2: (0.0, -2.368e-05, -1.5564e-07, -1.177e-09, 6.929e-12, 3.4891e-14),
    4: (0.0, -2.5119e-05, 3.4222e-08, -6.7319e-10, 3.7125e-12, -2.0868e-14),
    5: (0.0, 2.0886e-06, 6.579e-08, -6.4905e-10, 6.5032e-12, -2.6549e-14),
    7: (0.0, -2.2551e-05, 2.2428e-08, 4.6396e-10, 6.1312e-12, 5.6137e-14),
    8: (0.0, 2.4322e-05, 1.0926e-07, 1.1323e-09, 1.5914e-11, 1.4505e-13),
    9: (0.0, -3.1514e-06, -7.9866e-08, 8.6102e-10, 2.9418e-12, 7.0709e-15),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (88.798, 1.5, 1.744),  # 1
        (14.122, 5.5, None),
        (52.871, 5.0, 1.70055),
        (-201.597, d4, None),
        (17.271, 6.8, 1.58913),  # 5
        (-843.732, 5.67, None),
        (-45.779, 3.5, 1.84666),
        (400.336, 6.0, None),
        (-51.732, 3.6, 1.5168),
        (-26.792, d10, None),  # 10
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
