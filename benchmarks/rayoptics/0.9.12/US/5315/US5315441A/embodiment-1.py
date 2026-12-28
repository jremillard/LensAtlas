"""US5315441A/embodiment-1: camera lens, 11 elements, 28.6 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 28.6 / 1.41

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    17: (0.974, 1.644e-05, 1.61e-08, 1.721e-11, -6.229e-14),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (66.23, 2.0, (1.5168, 64.1)),  # 1
    (25.126, 13.9, None),
    (89.207, 4.7, (1.77279, 49.4)),
    (-164.124, 0.1, None),
    (87.119, 1.5, (1.48749, 70.4)),  # 5
    (23.125, 7.9, None),
    (-49.577, 9.0, (1.5186, 69.9)),
    (-15.69, 1.5, (1.51454, 54.6)),
    (462.539, 0.2, None),
    (33.228, 9.0, (1.80411, 46.5)),  # 10
    (-85.405, 5.0, None),
    (0.0, 7.55, None),  # 12: stop
    (-23.276, 3.6, (1.7481, 52.3)),
    (-19.731, 1.0, (1.7552, 27.6)),
    (-568.331, 1.0, None),  # 15
    (-122.249, 3.5, (1.77279, 49.4)),
    (-46.473, 0.5, None),
    (722.991, 9.3, (1.80411, 46.5)),
    (-21, 1.5, (1.86074, 23)),
    (-28.251, 38.1031, None),  # 20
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
