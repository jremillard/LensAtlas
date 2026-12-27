"""US9989739B2/table-14: camera lens, 7 elements, 3.415 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.415 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.60059261, 2.268, (1.517, 64.2)),  # 1
    (11.71672954, 6.388, None),
    (171.0954506, 1.964, (1.497, 81.61)),
    (7.542232659, 6.369, None),
    (52.34105639, 14.822, (1.65, 21.4)),  # 5
    (115.2784842, 0.372, None),
    (0.0, -0.298, None),  # 7: stop
    (13.34041502, 6.284, (1.565, 58)),
    (-7.823577101, 0.05, None),
    (-13.79655709, 0.311, (2.003, 19.32)),  # 10
    (-31.49346647, 0.05, None),
    (13.57241391, 3.966, (1.497, 81.61)),
    (-11.42685394, 0.05, None),
    (5.229260911, 1.884, (1.607, 26.6)),
    (3.577457521, 1.3, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 3.886, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-49.38964, 2.685188e-05, 8.272251e-07, -3.432431e-08, 7.664126e-10),
    6: (9.265141, -1.002209e-04, 4.024805e-05, -2.339853e-06, 6.628e-08),
    8: (-20.36229, 2.806958e-04, -1.284551e-05, -1.114095e-06, 2.122999e-08),
    9: (-0.6483023, -4.918573e-04, 1.049845e-05, -4.038131e-07, 5.599597e-10),
    14: (-2.26767, 2.079464e-04, -5.646389e-05, -2.861516e-08, 8.797136e-09),
    15: (-1.812224, 2.291781e-03, -1.231838e-04, 2.076613e-06, 3.228268e-08),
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
