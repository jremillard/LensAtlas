"""US7889441B2/example-1: miniature camera lens, 4 elements, 4.905 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.905 / 2.69

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (-92.0457, 0.0469987, -0.0816975, 0.0570241, -0.0245192, 0.0),
    2: (-1.9536, -0.0575322, 0.0373684, -0.0194362, 0.00167264, 0.0),
    3: (38.4485, -0.0876727, 0.0808933, -0.0329568, 0.00467278, 0.0),
    4: (-6.5984, -0.00755307, 0.0160916, -0.00463016, 0.000382715, 0.0),
    5: (118.4163, 0.0252424, -0.0177707, 0.00713316, -0.000919027, 0.0),
    6: (-6.1287, -0.0591461, 0.0347283, -0.0153311, 0.00389272, -0.000352452),
    7: (-21.3035, -0.0641858, 0.00671696, 0.000390142, -5.93522e-05, 0.0),
    8: (-4.4641, -0.0463899, 0.00806727, -0.00110297, 8.56988e-05, -2.8562e-06),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.4137, 1.355, (1.6935, 53.2)),  # 1: stop
    (-2.5751, 0.1299, None),
    (-10.7993, 0.7144, (1.68893, 31.2)),
    (2.5077, 0.578, None),
    (-26.9203, 1.3799, (1.5312, 56.5)),  # 5
    (-1.8043, 0.2526, None),
    (3.1338, 0.6424, (1.5312, 56.5)),
    (1.217, 0.373, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.0789, None),  # 10
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
