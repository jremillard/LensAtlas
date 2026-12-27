"""US8947788B2/embodiment-4: miniature camera lens, 7 elements, 3.35 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.35 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.2142, 0.329, (1.544, 55.9)),  # 1
    (2.94345, 0.08, None),
    (2.46042, 0.384, (1.544, 55.9)),
    (14.1212, 0.012, None),
    (0.0, 0.163, None),  # 5: stop
    (2.23652, 0.24, (1.634, 23.8)),
    (1.82377, 0.208, None),
    (7.7969, 0.773, (1.544, 55.9)),
    (-2.30223, 0.298, None),
    (-0.72832, 0.288, (1.634, 23.8)),  # 10
    (-1.1878, 0.03, None),
    (3.3195, 0.7, (1.53, 55.8)),
    (-1.26419, 0.202, None),
    (-186.4483, 0.424, (1.53, 55.8)),
    (1.00131, 0.7, None),  # 15
    (0.0, 0.15, (1.516, 64.1)),
    (0.0, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.05854, -1.23255e-02, 7.70529e-04, 7.09586e-03, 8.90748e-03, -3.11243e-03, 0.0),
    2: (-13.8007, -3.22732e-02, 2.70887e-02, -3.5033e-02, 1.14508e-01, 3.03482e-10, 0.0),
    3: (-7.59254, -3.22045e-02, 1.30369e-01, -3.72286e-01, 3.27617e-01, 3.32816e-01, -4.27632e-01),
    4: (-20.0, -6.86343e-02, -3.10218e-02, 1.15505e-01, -2.33483e-01, 1.09875e-01, -4.04522e-02),
    6: (-7.44068, -1.85173e-01, 1.70456e-01, -3.48762e-01, 2.52156e-01, 2.35822e-03, -2.26124e-01),
    7: (-3.60919, -1.59191e-01, 1.16297e-01, -1.12696e-01, 3.50754e-02, -2.0357e-02, -5.77217e-03),
    8: (3.0, -4.46198e-02, -1.85593e-02, 3.58744e-02, -2.9907e-02, -1.76946e-02, 1.71898e-02),
    9: (0.372475, -4.26839e-02, -4.20463e-02, 1.27154e-02, -3.52235e-03, 3.49338e-03, 1.279e-03),
    10: (-1.51861, 2.3082e-01, -3.7931e-01, 3.61408e-01, -2.10044e-01, 9.7096e-02, -2.38381e-02),
    11: (-1.92807, 8.51722e-02, -1.15248e-01, 1.05495e-01, -5.642e-02, 2.07635e-02, -3.55857e-03),
    12: (-3.07221, -1.03673e-01, 7.00659e-02, -2.66557e-02, 4.01634e-03, -3.93497e-04, 3.11161e-05),
    13: (-7.43426, 9.61676e-03, -1.30314e-02, 3.25775e-02, -1.9028e-02, 4.36138e-03, -3.54236e-04),
    14: (-1.0, -8.46158e-02, 1.94713e-02, -1.91902e-03, 1.56851e-04, 3.17822e-05, -7.05826e-06),
    15: (-6.01722, -4.51025e-02, 1.11753e-02, -2.17545e-03, 2.2726e-04, -1.41643e-05, 4.96442e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
