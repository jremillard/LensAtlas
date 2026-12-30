"""Zoom lens, 7 elements, 39.151 to 101.901 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.27, 7.765538),
    2: (7.77, 32.552617),
    3: (2.5, 72.552222),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.13335, 8.41416e-06, 1.69615e-07, 2.1728e-09, 1.09826e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (18.487, 2.0, 1.62004),  # 1
        (34.505, 1.86, None),
        (-16.948, 1.5, 1.883),
        (29.671, 0.1, None),
        (29.521, 4.72, 1.58913),  # 5
        (-20.948, 0.1, None),
        (44.524, 3.95, 1.48749),
        (-15.815, 0.5, None),
        (0.0, d9, None),
        (-42.67, 2.85, 1.7859),  # 10
        (-19.485, 2.33, None),
        (-18.058, 1.5, 1.713),
        (-337.171, 3.82, None),
        (-15.598, 1.5, 1.48749),
        (-42.133, d15, None),  # 15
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
