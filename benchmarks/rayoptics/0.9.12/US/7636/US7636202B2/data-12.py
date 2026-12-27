"""US7636202B2/data-12: zoom lens, 4 elements, 5.358 to 15.669 mm, f/3.33 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.358, 3.33, 11.78, 7.78),
    2: (10.585, 4.53, 4.07, 12.15),
    3: (15.669, 5.7, 1.5, 16.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.868, 9.04885e-04, 1.0627e-05, 2.60847e-07, 0.0),
    6: (-0.136, -6.47187e-05, -4.94017e-07, 5.38159e-06, -5.22063e-07),
    8: (0.0, 2.69143e-03, 1.32771e-04, -2.74676e-05, -8.1977e-07),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.91, 1.05, (1.7432, 49.34)),  # 1
        (3.901, 1.8, None),
        (6.598, 1.74, (2.0033, 28.27)),
        (10.102, d4, None),
        (0.0, -0.5, None),  # 5: stop
        (4.005, 4.0, (1.497, 81.61)),
        (-6.224, 1.2, (1.68893, 31.07)),
        (-26.605, d8, None),
        (0.0, 0.76, (1.57441, 62.84)),
        (0.0, 0.5, None),  # 10
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.39, None),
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
