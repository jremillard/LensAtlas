"""Zoom lens, 6 elements, 32.5 to 65 mm, f/4.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (8.53, 9.921515),
    2: (5.61, 18.834166),
    3: (2.1, 40.214912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000136525, 1.27898e-06, 2.77586e-08, 0.0),
    10: (0.0, 7.88879e-05, 2.34579e-07, 1.75997e-08, -1.06576e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (13.793, 2.3, 1.48749),  # 1
        (58.836, 0.96, None),
        (-19.302, 1.25, 1.834),
        (42.484, 0.8, None),
        (-38.944, 1.88, 1.688931),  # 5
        (-23.621, 0.92, None),
        (25.149, 3.8, 1.48749),
        (-10.909, 0.8, None),
        (0.0, d9, None),
        (-32.913, 2.62, 1.688931),  # 10
        (-20.182, 3.7, None),
        (-8.892, 1.4, 1.772499),
        (-39.435, d13, None),  # 13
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
