"""US7085070B2/embodiment-1: zoom lens, 8 elements, 3.249 to 9.744 mm, f/2.72 to 4.86. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d6, d9, d15, d20
    1: (3.2488, 2.7241, 0.898, 9.70505, 1.70893, 1),
    2: (5.63959, 3.4516, 3.28004, 4.27059, 4.75924, 1),
    3: (9.74406, 4.8572, 0.90004, 0.89565, 10.5163, 1),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    2: (0.0, -0.00063011, 6.3666e-06, -6.2546e-07),
    14: (0.0, 0.00029509, 5.8599e-05, 3.9534e-06),
    15: (0.0, 0.0041434, 0.00013121, 4.6939e-05),
    18: (0.0, 0.001825, 0.00010823, -2.0337e-05),
}  # fmt: skip


def rows(d6, d9, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.5439, 0.7, (1.8061, 40.92)),  # 1
        (6.2081, 1.7, None),
        (0.0, 6.8, None),
        (0.0, 0.15, None),
        (12.7178, 1.55, (1.72916, 54.68)),  # 5
        (-72.0943, d6, None),
        (-9.2239, 0.7, (1.6968, 55.53)),
        (6.5, 1.35, (1.84666, 23.78)),
        (18.7314, d9, None),
        (0.0, 0.0, None),  # 10: stop
        (4.79, 3.0, (1.7432, 49.34)),
        (-8, 0.7, (1.84666, 23.78)),
        (11.8703, 0.3, None),
        (8.3986, 1.0, (1.6935, 53.21)),
        (19.574, d15, None),  # 15
        (0.0, 4.4, None),
        (-6.4029, 1.0, (1.58313, 59.38)),
        (-5.3597, 0.7, None),
        (0.0, 0.6, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
