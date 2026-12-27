"""US10228544B2/embodiment-4: miniature camera lens, 8 elements, 2.947 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.947 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (123.6520124, 9.026, (1.544, 55.96)),  # 1
    (12.85947493, 11.278, None),
    (-37.58975527, 3.029, (1.544, 55.96)),
    (11.45743033, 4.042, None),
    (247.4872552, 31.485, (1.632, 22.57)),  # 5
    (-42.54033317, 8.607, None),
    (0.0, 0.89, None),  # 7: stop
    (35.30658554, 3.852, (1.544, 55.96)),
    (-13.87865763, 0.163, None),
    (14.72738122, 6.04, (1.544, 55.96)),  # 10
    (-23.25736171, 0.153, None),
    (-19.80915149, 5.952, (1.661, 20.4)),
    (6.929625558, 1.812, None),
    (10.62188524, 2.794, (1.544, 55.96)),
    (-15.6161778, 0.05, None),  # 15
    (14.46197761, 2.45, (1.544, 55.96)),
    (104.7433214, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.707, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.01593063, 3.935129e-07, 1.434603e-11, -1.081835e-13, -1.026609e-16),
    2: (-0.04744277, -4.442156e-05, -2.587461e-07, 2.026097e-09, -7.462679e-12),
    3: (-0.1805585, 1.993685e-05, -1.811665e-08, -6.771981e-10, 3.234072e-12),
    4: (-0.02894556, -8.723825e-05, -6.306283e-07, -3.927516e-09, 7.341719e-12),
    5: (50.0, -7.856272e-06, 2.046222e-07, -2.568776e-09, 1.995625e-12),
    6: (2.242388, 8.867021e-05, 8.520515e-08, -3.079563e-09, 9.624623e-12),
    8: (0.04276565, 1.056803e-04, -2.724374e-07, -2.6821e-09, 5.182198e-11),
    9: (-0.04925714, 1.628151e-04, -1.372988e-07, -2.485102e-09, 6.263814e-11),
    10: (-0.1418408, -1.849211e-05, -1.674442e-07, 2.382914e-09, 1.092929e-11),
    11: (-0.200967, -4.221994e-05, -8.504455e-07, -6.444595e-09, 3.863881e-10),
    12: (-3.466895, -2.327015e-05, -7.009103e-07, -2.246409e-08, 5.032919e-10),
    13: (-0.8928102, -2.639329e-04, 1.279884e-05, 2.378874e-08, 1.388638e-09),
    14: (-1.662759, -7.318238e-05, 1.508903e-06, 1.325312e-07, 4.990633e-09),
    15: (-13.99119, 3.522805e-04, 6.107416e-07, 6.39265e-08, 7.967132e-09),
    16: (-10.5679, -1.001933e-04, 3.448691e-06, 2.056321e-08, -7.472591e-09),
    17: (39.6302, -4.384214e-04, -9.822635e-06, -1.175943e-07, 3.435989e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
