"""US9971127B2/embodiment-2: camera lens, 7 elements, 3.564 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.564 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.26661295, 7.298, (1.723, 37.96)),  # 1
    (12.80057917, 8.737, None),
    (-47.01547062, 2.713, (1.54, 59.46)),
    (10.96331907, 4.87, None),
    (-49.73416268, 13.867, (2.003, 19.32)),  # 5
    (-24.82210772, 14.233, None),
    (0.0, -1.398, None),  # 7: stop
    (12.66765795, 3.491, (1.565, 58)),
    (-17.92107944, 3.21, None),
    (-37.35459919, 0.786, (2.003, 19.32)),  # 10
    (15.61403391, 3.269, None),
    (28.43288407, 6.271, (1.497, 81.61)),
    (-13.36462224, 0.05, None),
    (9.405612213, 10.0, (1.565, 58)),
    (36.44028077, 1.3, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.087497, 6.74305e-05, -1.015201e-07, -2.069615e-09, 3.483293e-12),
    9: (-9.006424, -8.398295e-05, 1.769062e-06, -2.620873e-08, 1.829963e-10),
    14: (-0.3596676, 2.582157e-05, 8.225359e-07, -7.975991e-09, 1.339976e-10),
    15: (-25.01625, 6.675425e-04, -4.72393e-06, 4.032167e-07, -2.321706e-09),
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
