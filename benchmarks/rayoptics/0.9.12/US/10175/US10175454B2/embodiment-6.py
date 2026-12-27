"""US10175454B2/embodiment-6: miniature camera lens, 6 elements, 2.14 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.14 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.173, 2.51, (1.804, 46.5)),  # 1
    (3.728, 4.218, None),
    (-6.372, 3.8, (1.639, 23.5)),
    (-5.477, 2.712, None),
    (0.0, -0.151, None),  # 5: stop
    (2.766, 1.8, (1.535, 55.7)),
    (-2.535, 0.08, None),
    (-7.902, 0.718, (1.639, 23.5)),
    (2.936, 0.387, None),
    (-7.388, 1.115, (1.535, 55.7)),  # 10
    (-1.747, 0.636, None),
    (-3.971, 0.55, (1.639, 23.5)),
    (16.198, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.612, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.5573, -2.4884e-03, 5.1867e-05, 1.7218e-06, -8.7788e-08, 0.0, 0.0),
    4: (-0.40093, 7.0752e-04, 1.8356e-05, -4.8022e-07, 0.0, 0.0, 0.0),
    6: (-0.68626, 1.4641e-03, 3.271e-03, -9.7552e-03, 7.4727e-03, -3.0934e-03, 0.0),
    7: (0.18609, -9.0324e-04, -2.7663e-02, 2.4701e-02, -1.2454e-02, 2.1397e-03, 0.0),
    8: (-89.112, -7.9042e-02, -1.7291e-02, 9.461e-03, 6.5752e-03, -7.3413e-03, 1.8922e-03),
    9: (-0.38239, -1.2888e-02, -3.9758e-03, 1.6479e-03, -7.2362e-05, 0.0, 0.0),
    10: (-90.0, 5.8161e-03, 4.671e-02, -2.7001e-02, 6.7683e-03, -6.8677e-04, 0.0),
    11: (-2.0708, 1.7969e-02, 2.4621e-03, 4.9743e-03, -1.5108e-03, 1.0696e-04, 0.0),
    12: (-14.566, 1.147e-02, -4.3964e-04, -3.7745e-04, 7.5023e-05, -4.1965e-06, 0.0),
    13: (-21.909, -9.401e-03, 1.6705e-03, -3.3511e-04, 3.5006e-05, -1.5869e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
