"""Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d13, d16, d18
    1: (1.62, 22.14, 8.28, 10.91, 0.02335637),
    2: (16.04, 7.72, 4.27, 14.92, 0.02307284),
    3: (23.33, 0.43, 7.57, 11.62, 0.03048425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.41e-06, -2.2e-09, -9.25e-12, 2.29e-14),
    10: (0.0, 9.9e-06, -2.61e-07, 5.32e-09, 1.92e-10),
    11: (0.0, 5.47e-05, -6.56e-08, 3.36e-10, 2.95e-10),
    14: (0.0, -4.69e-05, -1.33e-07, -2.07e-09, 9.18e-11),
    15: (0.0, -6.27e-05, -1.64e-06, -9.43e-09, 2.24e-10),
    16: (0.0, 0.0001, 2.16e-07, -2.55e-09, 6.92e-11),
}  # fmt: skip


def rows(d3, d8, d13, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (27.01, 1.71, 1.805),  # 1
        (18.92, 6.86, 1.589),
        (-158.3, d3, None),
        (34.09, 1.14, 1.834),
        (10.35, 3.92, None),  # 5
        (-12.32, 1.14, 1.697),
        (13.92, 3.29, 1.847),
        (-89.72, d8, None),
        (0.0, 0.57, None),
        (16.78, 4.29, 1.589),  # 10
        (-27.46, 5.66, None),
        (-19.43, 1.14, 1.847),
        (642.89, d13, None),
        (13.95, 1.14, 1.689),
        (9.32, 6.43, 1.492),  # 15
        (-15.55, d16, None),
        (0.0, 8.29, 1.517),
        (0.0, d18, None),  # 18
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
