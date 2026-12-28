"""US7599123B2/example-2: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d15, d20
    1: (18.54, 3.62, 31.049, 4.28, 12.092, 39.182877),
    2: (35.09, 3.62, 9.706, 9.611, 6.761, 52.519182),
    3: (53.4, 5.78, 3.291, 14.668, 1.703, 65.080038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.6, -5.9986e-07, -1.179e-08, 5.8548e-11, -9.8309e-14),
}  # fmt: skip


def rows(d6, d11, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (135.0, 1.5, (1.5168, 64.12)),  # 1
        (17.3, 0.1, (1.55389, 38.09)),
        (14.903, 12.0, None),
        (-50.108, 1.0, (1.5168, 64.12)),
        (68.845, 2.9, (1.71736, 29.52)),  # 5
        (-294.198, d6, None),
        (44.807, 1.5, (1.71736, 29.52)),
        (19.131, 3.7, (1.5168, 64.12)),
        (-56.682, 0.1, None),
        (21.025, 2.5, (1.5168, 64.12)),  # 10
        (218.524, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (-61.923, 2.0, (1.80518, 25.43)),
        (-14.412, 1.0, (1.804, 46.58)),
        (38.179, d15, None),  # 15
        (-350.143, 2.7, (1.5168, 64.12)),
        (-21.244, 0.1, None),
        (68.101, 4.8, (1.5168, 64.12)),
        (-16.293, 1.0, (1.7552, 27.51)),
        (-59.884, d20, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
