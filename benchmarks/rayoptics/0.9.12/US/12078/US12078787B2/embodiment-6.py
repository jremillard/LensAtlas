"""US12078787B2/embodiment-6: telephoto lens, 5 elements, 21.3 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 21.3 / 2.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.031, 1.351, (1.545, 56.1)),  # 1
    (-210.987, 0.748, None),
    (0.0, 0.193, None),  # 3: stop
    (10.599, 0.653, (1.566, 37.4)),
    (40.61, 0.477, None),  # 5
    (10.246, 1.056, (1.66, 20.4)),
    (3.973, 1.881, None),
    (-3.239, 0.965, (1.544, 56)),
    (-3.598, 0.259, None),
    (16.963, 0.554, (1.66, 20.4)),  # 10
    (25.283, 0.5, None),
    (0.0, 15.0, (1.517, 64.2)),
    (0.0, 2.408, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.28143, 3.9081e-05, 1.9875e-05, -2.9861e-06, 6.1408e-07, -3.9595e-08, 8.9695e-10),
    2: (-49.493, -5.0141e-04, -4.0391e-06, 1.4903e-05, -1.4553e-06, 5.4476e-08, -6.9868e-10),
    4: (-4.2147, 9.2278e-04, -5.9876e-04, 1.4576e-04, -1.4586e-05, 5.071e-07, -1.3403e-09),
    5: (95.248, 1.8259e-03, -6.8478e-04, 1.5636e-04, -2.0109e-05, 1.1693e-06, -2.318e-08),
    6: (-30.778, -1.1508e-03, 5.4664e-04, -1.629e-04, 1.7482e-05, -6.6518e-07, 5.1139e-09),
    7: (-1.1712, -6.9016e-03, 1.9416e-03, -5.1397e-04, 7.4756e-05, -5.8613e-06, 2.1502e-07),
    8: (-0.1697, 7.5403e-03, 1.0116e-03, -2.8227e-04, 4.4669e-05, -3.8125e-06, 1.6541e-07),
    9: (-2.9909, -1.3659e-03, 1.066e-03, -1.8074e-04, 2.1351e-05, -1.4034e-06, 3.8105e-08),
    10: (17.342, -7.5596e-03, 7.4992e-04, 8.6625e-06, -8.6675e-06, 6.0991e-07, -1.4569e-08),
    11: (30.994, -7.9858e-03, 7.4109e-04, 7.5012e-06, -8.3601e-06, 6.632e-07, -1.8387e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
