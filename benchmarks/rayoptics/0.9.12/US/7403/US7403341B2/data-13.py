"""US7403341B2/data-13: zoom lens, 4 elements, 5.885 to 17.041 mm, f/3.3 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.885, 3.3, 12.05, 8.39),
    2: (11.521, 4.48, 4.17, 13.02),
    3: (17.041, 5.65, 1.5, 17.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.148, 9.34434e-04, 1.43105e-05, -9.06925e-07, 2.34642e-08),
    6: (-0.227, -1.66242e-05, 9.999e-05, -1.35791e-05, 1.00549e-06),
    8: (0.0, 2.25782e-03, 2.26033e-04, -1.07638e-05, 2.82873e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (280.308, 1.16, (1.8061, 40.92)),  # 1
        (4.306, 1.27, None),
        (7.232, 2.09, (2.00069, 25.46)),
        (15.661, d4, None),
        (0.0, -0.5, None),  # 5
        (4.129, 3.8, (1.497, 81.61)),
        (-6.751, 1.44, (1.68893, 31.08)),
        (-33.079, d8, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 10
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.6, None),  # 12: stop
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
        sm.add_surface([radius, thickness, *(glass or ())])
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
print(json.dumps(out))
