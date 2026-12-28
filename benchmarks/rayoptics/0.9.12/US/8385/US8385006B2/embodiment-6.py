"""US8385006B2/embodiment-6: miniature camera lens, 6 elements, 4.75 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.75 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (2.15249, 0.617, (1.544, 55.9)),
    (-8.3282, 0.1, None),
    (-9.4232, 0.388, (1.632, 23.4)),
    (-8.8072, 0.12, None),  # 5
    (-17.1677, 0.3, (1.614, 25.6)),
    (3.6255, 0.899, None),
    (-3.1211, 0.644, (1.53, 55.8)),
    (-3.1092, 0.081, None),
    (1.7967, 0.784, (1.53, 55.8)),  # 10
    (1.44315, 0.15, None),
    (1.75926, 0.417, (1.544, 55.9)),
    (1.95178, 0.7, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.302, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.530262, -3.52973e-03, -1.62487e-03, -1.93803e-02, -2.9158e-04, 0.0, 0.0),
    3: (-33.5619, -1.50932e-02, -2.91399e-02, -1.36497e-02, 1.06037e-02, 0.0, 0.0),
    4: (-56.9788, -4.46232e-03, -2.29821e-02, 1.91527e-03, 1.86133e-02, -3.35756e-03, 0.0),
    5: (-1.59941, -1.83378e-03, 3.13611e-04, -7.18608e-04, -1.63033e-04, 0.0, 0.0),
    6: (91.3723, -5.69047e-04, -9.27822e-05, 1.69487e-04, -1.04122e-03, 0.0, 0.0),
    7: (1.87261, 2.65235e-02, -3.18407e-02, 3.84778e-02, -1.88278e-02, 4.71828e-03, 0.0),
    8: (-30.3803, 3.31423e-02, -4.3194e-02, 1.95554e-02, -4.38054e-03, -4.06202e-04, 0.0),
    9: (0.362127, -1.4426e-02, 2.18114e-02, -4.20389e-03, -5.80357e-04, 1.1072e-04, 0.0),
    10: (-9.77778, -5.99117e-02, 1.69295e-02, -4.09539e-04, -8.62579e-04, 1.18682e-04, -2.47769e-06),
    11: (-19.5351, -3.18215e-02, 8.1131e-03, -1.79669e-03, 1.31304e-04, -4.93833e-06, 0.0),
    12: (-30.5852, -1.1953e-02, 6.01147e-04, 2.02782e-05, 7.63863e-06, 1.02917e-06, -2.6186e-07),
    13: (-4.65636, -2.36748e-02, 2.24707e-03, 5.01172e-05, -1.04778e-05, -4.84331e-07, 5.75116e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
