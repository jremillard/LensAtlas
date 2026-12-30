"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (3.24, 9.0, 24.339, 7.849894),
    2: (19.24, 6.867, 10.741, 38.56268),
    3: (36.24, 1.388, 2.5, 74.237556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.0486e-06, 1.3352e-08, -2.0956e-10, 1.2744e-12, -2.8614e-15),
    5: (0.0, 1.5438e-05, -8.5441e-09, 3.852e-10, -1.7754e-12, -2.7882e-15),
    8: (0.0, 2.7189e-05, 1.0225e-08, 2.2886e-09, -1.1306e-11, -2.9531e-14),
    15: (0.0, 9.3563e-06, 4.1482e-07, -1.7017e-08, 2.2823e-10, -4.608e-14),
    17: (0.0, 6.064e-06, -1.0928e-07, 3.5619e-09, -1.7088e-11, -9.951e-15),
    18: (0.0, -1.6264e-05, -1.3371e-07, 1.8474e-09, 5.6204e-12, -9.9199e-14),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.314, 2.5, 1.84666),  # 1
        (24.37, 0.5, None),
        (27.548, 4.803, 1.5168),
        (640.381, d4, None),
        (-53.447, 1.7, 1.807),  # 5
        (13.245, 0.4, None),
        (13.812, 4.5, 1.78472),
        (83.179, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.7, None),  # 10
        (0.0, 0.5, None),
        (21.427, 1.735, 1.84666),
        (13.712, 0.3, None),
        (14.36, 4.706, 1.51728),
        (-21.848, 0.2, None),  # 15
        (0.0, d16, None),
        (-91.233, 4.5, 1.84666),
        (-26.641, 3.5, None),
        (-14.378, 1.2, 1.744),
        (130.803, d20, None),  # 20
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
