"""US8208205B2/embodiment-9: zoom lens, 5 elements, 6.68 to 18.95 mm, f/3.31 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (6.68, 3.31, 13.96, 10.76, 0.985004),
    2: (12.82, 4.53, 3.86, 15.44, 0.988683),
    3: (18.95, 5.76, 0.3, 20.12, 0.994133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.371092, -3.62957e-04, 7.04205e-06, -5.85284e-07, 1.10575e-08),
    5: (0.0, -9.28525e-04, -2.57481e-05, -1.41762e-05, 5.24145e-07),
    6: (0.0, -1.26401e-03, -8.51305e-05, 0.0, 0.0),
    10: (0.0, 1.87968e-03, 1.27564e-04, -2.86218e-06, -4.5082e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.465, 1.0, (1.85135, 40.1)),  # 1: stop
        (8.69, 1.8, None),
        (17.014, 1.5, (1.84666, 23.8)),
        (-130.205, d4, None),
        (5.388, 2.0, (1.59201, 67)),  # 5
        (-9.087, 0.3, None),
        (-4.695, 0.8, (1.51633, 64.1)),
        (-5.288, 0.1, None),
        (17.629, 0.5, (1.80486, 24.7)),
        (6.292, d10, None),  # 10
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d12, None),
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
