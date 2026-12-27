"""US9851536B2/table-29: miniature camera lens, 7 elements, 6.731 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.731 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.576054873, 0.584, (1.565, 58)),  # 1
    (10.73151703, 0.146, None),
    (0.0, 0.0, None),  # 3: stop
    (4.349729546, 0.3, (1.65, 21.4)),
    (3.901701278, 0.466, None),  # 5
    (-105.5977355, 0.736, (1.565, 58)),
    (-7.33624907, 0.6, None),
    (-12.30461992, 1.093, (1.565, 58)),
    (-5.404219933, 0.305, None),
    (-2.042065329, 1.038, (1.65, 21.4)),  # 10
    (-2.662144583, 0.299, None),
    (5.225384838, 1.002, (1.565, 58)),
    (-40.50587392, 1.179, None),
    (-5.140384905, 0.683, (1.583, 30.2)),
    (7.455490677, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.3983741, 2.913392e-03, 1.441858e-04, 3.44472e-04, -5.586964e-05, -2.288119e-05, 1.485701e-05, -1.930238e-06),
    2: (-48.97919, -1.075801e-03, 3.517095e-03, -6.440188e-04, -2.956724e-04, 1.964145e-04, -3.377318e-05, 3.169793e-07),
    4: (-13.46812, -4.722246e-03, -1.071444e-03, 5.560008e-04, -2.875384e-04, 5.202399e-05, 3.415657e-07, -1.357556e-07),
    5: (1.70944, -2.15724e-02, -1.504717e-04, 6.756521e-04, -2.753827e-04, -3.828904e-05, 3.001792e-05, -1.415328e-07),
    6: (27.96516, -1.142048e-02, -2.380434e-03, 1.308695e-04, -7.922573e-04, 2.490353e-04, -2.851243e-05, 1.5595e-07),
    7: (13.48422, -1.289707e-02, -2.113505e-03, 6.04795e-04, -4.718839e-04, 1.789349e-04, -4.58675e-05, 7.552034e-06),
    8: (30.02689, -1.813933e-02, -1.073421e-03, -1.864017e-04, 2.914704e-05, -3.549875e-06, -3.256825e-06, 1.187434e-06),
    9: (1.878477, -1.091857e-02, -9.800727e-04, -1.534843e-04, -3.106815e-05, 1.443849e-05, -2.111326e-06, 6.795226e-08),
    10: (-0.4254837, 2.799566e-02, -5.491994e-03, 1.122697e-03, -1.115266e-04, 1.182262e-05, -8.161698e-07, 5.681613e-08),
    11: (-0.5629283, 1.213832e-02, -2.342425e-03, 5.035552e-04, -4.841164e-05, 3.361279e-06, -1.48619e-07, 2.219835e-09),
    12: (-1.475158, -1.093232e-02, 1.697719e-03, -2.142729e-04, 1.249698e-05, -3.643681e-07, 6.388407e-09, -7.002687e-11),
    13: (43.34642, -8.871208e-03, 2.900021e-03, -3.845059e-04, 2.474663e-05, -8.481899e-07, 1.49145e-08, -1.033092e-10),
    14: (-0.007079531, -5.211838e-03, 1.558862e-03, -1.638382e-04, 9.868077e-06, -3.37365e-07, 5.996697e-09, -4.078697e-11),
    15: (-5.361072, -4.787415e-03, 4.143097e-04, -2.918764e-05, 1.306532e-06, -3.618409e-08, 5.531837e-10, -3.615103e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
