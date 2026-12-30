"""Projection television lens with a thin correction lens, 6 lenses, f = 105 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10
    1: (40.52,),
    2: (39.53,),
    3: (38.83,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -1.719e-07, -2.179e-10, 1.418e-13, -6.286e-17, 1.324e-20, -9.909e-25),
    2: (0.0, 2.117e-07, -4.171e-11, 4.646e-14, 1.583e-17, -1.45e-20, 3.482e-24),
    9: (0.0, 2.25e-07, 4.005e-10, -3.712e-14, 6.671e-17, -1.314e-20, -1.611e-24),
    10: (0.0, 7.114e-07, 4.129e-10, 6.262e-15, 1.164e-17, 3.025e-20, -9.399e-24),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (89.851, 16.0, 1.491),  # 1
        (452.287, 15.205, None),
        (-141.472, 5.0, 1.62),
        (111.221, 1.2, None),
        (113.348, 32.5, 1.517),  # 5
        (-113.348, 0.2, None),
        (84.35, 25.0, 1.517),
        (-1933.295, 21.747, None),
        (-205.505, 9.0, 1.491),
        (-112.793, d10, None),  # 10
        (-57.034, 5.5, 1.62),
        (0.0, 3.365078, None),  # 12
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
