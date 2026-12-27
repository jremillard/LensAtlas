"""US9989738B2/embodiment-2: camera lens, 7 elements, 3.437 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.437 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.50757318, 9.279, (1.639, 44.87)),  # 1
    (12.05392749, 8.473, None),
    (-37.44949696, 2.801, (1.497, 81.61)),
    (8.93672877, 6.19, None),
    (51.88883742, 24.538, (1.565, 54.5)),  # 5
    (-12.72923643, -1.247, None),
    (0.0, 2.521, None),  # 7: stop
    (10.10585928, 6.786, (1.497, 81.61)),
    (-34.53027878, 2.035, None),
    (-26.46080081, 1.608, (1.65, 21.4)),  # 10
    (5.567221984, 0.237, None),
    (7.145920088, 4.996, (1.565, 58)),
    (-16.64147034, 0.48, None),
    (8.716076519, 3.65, (1.565, 58)),
    (17.72512039, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.738, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (11.46735, -3.949023e-06, 8.219508e-07, -6.550587e-09, 1.404898e-10),
    6: (-2.785265, -5.401769e-05, 4.584962e-07, -7.306179e-09, 9.450697e-11),
    10: (5.261186, -1.89595e-04, 4.999297e-07, 5.663454e-08, -8.225956e-10),
    11: (-2.471963, 1.224866e-05, 3.303553e-06, -6.429313e-08, -3.863433e-10),
    12: (-3.876077, 3.705964e-04, 5.472397e-06, 3.53316e-08, -2.607466e-10),
    13: (-12.83379, 2.125013e-04, 1.47201e-05, 7.95568e-09, 1.689258e-08),
    14: (0.2542249, 1.418949e-05, 1.322261e-06, -1.831555e-07, 7.925925e-09),
    15: (-14.73798, -4.619094e-04, -6.666258e-06, -1.307515e-07, 2.829544e-08),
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
