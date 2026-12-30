"""Zoom lens, 9 elements, 7.8 to 39 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.4, 21.33, 8.65, 1.93),
    2: (5.42, 16.32, 12.44, 0.83),
    3: (11.04, 10.7, 14.32, 1.76),
    4: (18.82, 2.91, 20.73, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -5.8725e-05, -7.0038e-07, 2.3474e-09),
    10: (0.0, 3.1463e-05, 4.4216e-06, 3.0287e-07),
    11: (0.0, 0.00025506, 5.4812e-06, 4.1894e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (34.626, 1.0, 1.84666),  # 1
        (23.564, 3.22, 1.72916),
        (1968.636, d3, None),
        (28.492, 0.8, 1.883),
        (7.969, 3.1, None),  # 5
        (-22.619, 0.8, 1.7725),
        (26.502, 0.4, None),
        (13.471, 2.34, 1.84666),
        (114.186, d9, None),
        (10.575, 2.8, 1.58913),  # 10
        (-29.216, 0.1, None),
        (5.71, 2.26, 1.497),
        (9.621, 1.0, 1.84666),
        (4.572, d14, None),
        (13.984, 2.5, 1.6968),  # 15
        (47.948, d16, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
