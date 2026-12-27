"""US7986467B2/table-10: zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.86 to 5.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12
    1: (3.71, 2.86, 1.1, 7.17, 2.93),
    2: (6.25, 3.69, 2.97, 3.26, 4.98),
    3: (10.57, 5.47, 1.25, 0.6, 9.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.528e-04, -6.44e-05, 3.741e-06, 0.0),
    6: (0.0, -3.431e-04, -5.939e-05, 6.659e-06, -2.066e-07),
    7: (0.0, 8.612e-04, 1.061e-05, 4.841e-06, -1.473e-06),
    9: (0.0, -3.892e-03, -1.514e-04, -3.825e-05, -8.622e-06),
    10: (0.0, 9.612e-03, -1.028e-03, 2.013e-05, 0.0),
    12: (0.0, -4.481e-03, 2.814e-05, 2.471e-03, -8.527e-04),
    14: (0.0, 8.001e-03, -7.89e-04, 1.0624e-04, -3.293e-06),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.844, 0.6, (2.082, 30.1)),  # 1: stop
        (6.904, 1.26, None),
        (0.0, 5.5, (1.834, 37.3)),
        (0.0, 0.2, None),
        (19.005, 1.55, (1.583, 30)),  # 5
        (-7.974, d6, None),
        (-5.572, 0.5, (1.53, 55.8)),
        (36.961, d8, None),
        (3.088, 1.71, (1.583, 59.5)),
        (-4.841, 0.4, None),  # 10
        (13.115, 1.4, (1.821, 24.1)),
        (2.218, d12, None),
        (-8.473, 1.54, (1.53, 55.8)),
        (-3.322, 1.14, None),
        (0.0, 0.5, (1.517, 64.2)),  # 15
        (0.0, 0.5, None),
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
