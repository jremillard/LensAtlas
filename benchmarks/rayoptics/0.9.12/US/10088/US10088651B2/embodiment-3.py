"""US10088651B2/embodiment-3: miniature camera lens, 4 elements, 1.047 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.047 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.015, None),  # 1: stop
    (0.7903091, 0.229, (1.545, 55.96)),
    (6.47327343, -0.01, None),
    (0.0, 0.074, None),
    (4.11037422, 0.172, (1.642, 22.46)),  # 5
    (2.481699252, 0.06, None),
    (-1.021931876, 0.354, (1.545, 55.96)),
    (-0.294778644, 0.031, None),
    (1.455554222, 0.187, (1.642, 22.46)),
    (0.374051846, 0.167, None),  # 10
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.185, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.9943587, -8.777263e-01, 1.20063e+01, -3.230222e+02, 3.257668e+03, -1.436704e+04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0000000006783256, -1.192356e+00, -3.502076e+01, 3.846664e+02, -2.171244e+03, 2.776313e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-0.0000001349502, -2.818134e+00, 2.217158e-01, -8.473413e+02, 1.582412e+04, -1.149154e+05, 2.992026e+05, 0.0, 0.0, 0.0),
    6: (0.0000001598331, 2.615176e+00, -4.101508e+01, 2.349663e+02, -4.484618e+02, -2.175237e+03, 7.7957e+03, 0.0, 0.0, 0.0),
    7: (-2.415964, 6.16199e+00, -1.527974e+01, -6.40957e+02, 1.040569e+04, -7.532837e+04, 2.654686e+05, -3.64344e+05, 0.0, 0.0),
    8: (-6.1886, -5.725791e+00, 2.205151e+02, -5.878439e+03, 8.969797e+04, -8.39201e+05, 4.929305e+06, -1.774634e+07, 3.579891e+07, -3.094006e+07),
    9: (-22.77155, 1.138356e+01, -2.16486e+02, 2.109969e+03, -1.361432e+04, 6.018503e+04, -1.81649e+05, 3.571159e+05, -4.090689e+05, 2.056724e+05),
    10: (-0.8056962, -5.649359e+00, 1.184225e+01, -1.980304e+01, 6.485162e+01, -4.168895e+02, 1.462712e+03, -2.701704e+03, 2.562386e+03, -9.943657e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
