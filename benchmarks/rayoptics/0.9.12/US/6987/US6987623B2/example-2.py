"""US6987623B2/example-2: zoom lens, 7 elements, 15.995 to 10.894 mm, f/3.57 to 3.58. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d8, d13
    1: (15.995, 3.57, 2.0, 50.281624),
    2: (10.894, 3.58, 14.083, 38.19887),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.2117e-05, -1.5061e-15, -1.84e-20, -2.3291e-25),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (68.0, 1.5, 1.804),  # 1
        (16.5574, 11.5166, None),
        (-2260.8901, 1.5, 1.804),
        (30.2068, 9.0698, None),
        (25.3773, 11.0, 1.5927),  # 5
        (-19.4665, 11.0, 1.7432),
        (58.8171, 11.0513, None),
        (0.0, d8, None),  # 8: stop
        (26.6193, 9.4624, 1.497),
        (-31.9272, 8.5344, None),  # 10
        (-52.2854, 11.0, 1.497),
        (-14.2167, 1.5, 1.84666),
        (-21.7709, d13, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
