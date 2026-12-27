"""US8098301B2/embodiment-1: zoom lens, 8 elements, 4.64 to 13.23 mm, f/2.87 to 5.58. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d9, d14
    1: (4.64, 2.87, 1.35, 8.81, 3.8),
    2: (7.83, 3.91, 3.44, 3.55, 6.96),
    3: (13.23, 5.58, 1.35, 0.65, 11.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.859e-04, -5.509e-05, 5.996e-06, 0.0),
    6: (0.0, -6.503e-04, -4.962e-05, 6.635e-06, -3.189e-08),
    10: (0.0, -1.479e-03, 5.004e-05, -1.637e-05, 2.944e-07),
    11: (0.0, 7.641e-04, 7.094e-05, -2.347e-05, 1.185e-06),
    15: (0.0, 1.685e-03, 0.0, 0.0, 0.0),
    16: (0.0, 7.058e-03, 5.079e-05, -2.526e-05, 2.518e-06),
}  # fmt: skip


def rows(d6, d9, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (233.083, 0.55, (1.847, 23.8)),  # 1: stop
        (9.115, 1.47, None),
        (0.0, 6.7, (1.834, 37.3)),
        (0.0, 0.4, None),
        (65.617, 1.19, (1.607, 27)),  # 5
        (-15.172, d6, None),
        (-8.085, 0.5, (1.53, 55.8)),
        (8.354, 1.17, (1.607, 27)),
        (239.774, d9, None),
        (4.262, 1.75, (1.583, 59.5)),  # 10
        (-10.571, 0.5, None),
        (5.333, 1.6, (1.689, 31.2)),
        (-4.708, 0.6, (1.847, 23.8)),
        (2.626, d14, None),
        (-10.648, 1.72, (1.53, 55.8)),  # 15
        (-3.665, 1.1, None),
        (0.0, 0.5, (1.517, 64.2)),
        (0.0, 0.8, None),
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
