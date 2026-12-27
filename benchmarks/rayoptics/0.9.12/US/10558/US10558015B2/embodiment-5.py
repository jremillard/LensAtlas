"""US10558015B2/embodiment-5: camera lens, 6 elements, 2.856 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.856 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (101.6590332, 6.845, (1.497, 81.61)),  # 1
    (9.323378283, 6.375, None),
    (-35.12974147, 2.095, (1.497, 81.61)),
    (7.79031713, 14.654, None),
    (14.56844242, 5.834, (1.565, 58)),  # 5
    (-7.314881266, -1.05, None),
    (0.0, 2.016, None),  # 7: stop
    (6.735765976, 2.898, (1.517, 64.2)),
    (-11.96388133, 0.059, None),
    (-18.49414222, 3.004, (2.003, 19.32)),  # 10
    (7.267793195, 1.764, None),
    (10.27041163, 3.105, (1.565, 58)),
    (-58.29395728, 0.8, None),
    (0.0, 0.5, (1.517, 64.13)),
    (0.0, -0.002, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-21.35118, 1.601261e-04, -5.602887e-05, 1.532181e-06, -6.230794e-08),
    6: (0.6375422, 2.842179e-04, 3.788177e-06, -3.993838e-07, 2.233592e-08),
    12: (6.983461, -3.331122e-03, -2.359219e-04, 1.047502e-05, -3.208896e-06),
    13: (48.10603, -5.550626e-04, -1.001153e-04, -2.060758e-05, 1.038766e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
