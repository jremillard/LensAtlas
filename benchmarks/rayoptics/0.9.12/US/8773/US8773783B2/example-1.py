"""US8773783B2/example-1: camera lens, 10 elements, 85 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 85 / 1.24

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -3.80413e-09, 2.51918e-11, -4.18559e-14, 3.29624e-17),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (131.811, 4.83, (1.84666, 23.8)),  # 1
    (449.845, 0.15, None),
    (48.334, 13.3, (1.59522, 67.7)),
    (129.402, 0.15, None),
    (44.37, 15.42, (1.59522, 67.7)),  # 5
    (294.068, 0.88, (1.76499, 15)),
    (1408.144, 2.25, (1.84666, 23.8)),
    (24.597, 14.12, None),
    (0.0, 8.99, None),  # 9: stop
    (-27.489, 3.84, (1.76182, 26.5)),  # 10
    (132.719, 10.5, (1.91082, 35.3)),
    (-43.321, 0.15, None),
    (253.916, 3.58, (1.90366, 31.3)),
    (-97.609, 0.99, None),
    (198.461, 1.54, (1.65412, 39.7)),  # 15
    (62.998, 3.52, (1.72916, 54.7)),
    (763.404, 38.35, None),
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
