"""US7855841B2/embodiment-1: zoom lens, 8 elements, 11.64 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 11.64 / 2.68

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (-1e-06, -0.00139, 7.6e-05, -2.15e-05, 1.11e-06),
    9: (-1e-06, 0.00119, 0.000119, -2.96e-05, 2.06e-06),
    13: (-1e-06, -0.0118, 0.0047, -0.00172, 0.000256),
    14: (-1e-06, -0.0109, 0.00491, -0.00165, 0.000217),
    15: (-1e-06, 0.000338, -0.000151, 2.97e-05, -6.33e-07),
    16: (-1e-06, 0.00324, -0.00027, 2.19e-05, 5.09e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11, 0.5, (1.9036, 31.3)),  # 1
    (4.48, 1.75, None),
    (0.0, 4.8, (1.9036, 31.3)),
    (0.0, 0.383, None),
    (-13.2, 0.4, (1.67, 47.2)),  # 5
    (7.28, 1.35, (1.9229, 20.9)),
    (37.5, 0.5687, None),
    (4.0675, 1.6, (1.5891, 61.3)),
    (-25.543, 0.44, None),
    (8.24, 0.4, (1.9036, 31.3)),  # 10
    (2.84, 2.11, (1.5168, 64.2)),  # 11: stop
    (-8.16, 4.82663, None),
    (-15.052, 0.4, (1.5312, 56)),
    (3.6637, 4.87607, None),
    (-31.729, 1.6, (1.5312, 56)),  # 15
    (-4.337, 2.38, None),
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
