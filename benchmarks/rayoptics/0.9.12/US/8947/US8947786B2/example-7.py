"""Zoom lens, 12 elements, 2.75 to 9.47 mm, f/1.49 to 2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.14  # no value depends on it

POSITIONS = {  # d14, d15, d23
    1: (16.22, 11.71, 5.0),
    2: (2.44, 6.53, 10.18),
    3: (2.13, 1.35, 15.37),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    16: (2.33674, 3.1413e-05, -0.000492477, 4.90741e-05, -7.15532e-06, -4.32354e-06, 1.09342e-08, 2.90526e-07, -6.23907e-08, -4.72063e-09, -3.62859e-10, 7.07532e-10, 2.91686e-11, -1.12824e-11, -3.92963e-12, -3.16009e-13, 5.35843e-14, 4.43838e-14, -5.34791e-15),
    17: (-159849.0, 7.91782e-05, 0.000696254, -0.000329378, 0.000105806, -1.02914e-05, -1.77944e-06, -6.89067e-08, 8.57574e-08, 1.17004e-08, -3.26422e-09, 1.53657e-10, -1.21275e-10, 5.55279e-12, 3.41109e-12, 3.33922e-13, -6.24197e-14, -2.10377e-14, 2.60884e-15),
}  # fmt: skip


def rows(d14, d15, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (31.018, 4.0, 1.7725),  # 1
        (21.8947, 4.52, None),
        (29.5193, 4.0, 1.48749),
        (13.9897, 3.76, None),
        (22.4382, 1.0, 1.48749),  # 5
        (10.4099, 3.84, None),
        (26.6269, 0.8, 1.48749),
        (8.6909, 4.42, None),
        (-36.7758, 0.8, 1.75455),
        (43.757, 0.1, None),  # 10
        (18.4874, 2.6, 1.84666),
        (-57.862, 0.67, None),
        (-21.6439, 0.8, 1.82626),
        (-496.7408, d14, None),
        (0.0, d15, None),  # 15
        (10.7317, 2.48, 1.497),
        (369.1512, 0.1, None),
        (21.7834, 0.8, 1.72916),
        (9.7866, 4.89, 1.43875),
        (-9.3938, 0.1, None),  # 20
        (17.2344, 0.8, 1.8061),
        (7.1449, 5.99, 1.43875),
        (-274.3322, d23, None),
        (0.0, 1.5, 1.51633),
        (0.0, 2.0, None),  # 25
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
