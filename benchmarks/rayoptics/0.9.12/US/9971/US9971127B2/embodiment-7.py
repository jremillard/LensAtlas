"""US9971127B2/embodiment-7: camera lens, 7 elements, 3.548 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.548 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (66.17875198, 2.175, (1.569, 56.04)),  # 1
    (9.620453189, 6.061, None),
    (-68.64268359, 2.043, (1.497, 81.61)),
    (6.823660148, 10.858, None),
    (16.41979029, 10.144, (1.565, 58)),  # 5
    (-10.60847856, -0.602, None),
    (0.0, 2.497, None),  # 7: stop
    (7.763220985, 4.232, (1.565, 58)),
    (-11.11542134, 0.05, None),
    (-60.62447362, 3.077, (2.003, 19.32)),  # 10
    (6.301812305, 1.718, None),
    (9.331032499, 1.424, (1.497, 81.61)),
    (31.76865563, 1.049, None),
    (11.13231175, 0.968, (2.001, 29.13)),
    (21.18447334, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.632, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-13.58636, 2.426764e-04, -6.480474e-06, 1.12611e-07, 2.676202e-11),
    6: (-5.641282, -5.9574e-04, 1.969887e-05, -4.37991e-07, 6.10799e-09),
    8: (-0.8337465, -1.959381e-04, 7.487283e-06, -2.410507e-07, 2.565746e-09),
    9: (1.738905, 3.500925e-04, 8.355636e-06, -2.389796e-07, 5.462664e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
