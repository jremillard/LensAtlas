"""US12078787B2/embodiment-7: telephoto lens, 5 elements, 22.75 mm, f/3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 22.75 / 3.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.825, 1.9, (1.545, 56.1)),  # 1
    (71.344, 0.21, None),
    (0.0, -0.16, None),  # 3: stop
    (10.333, 1.077, (1.544, 56)),
    (27.353, 0.05, None),  # 5
    (9.672, 1.071, (1.639, 23.5)),
    (4.241, 1.025, None),
    (0.0, 1.123, None),
    (-3.628, 1.35, (1.544, 56)),
    (-3.931, 0.445, None),  # 10
    (24.413, 1.1, (1.66, 20.4)),
    (33.597, 13.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.563, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.38807, -8.5438e-05, 4.3121e-05, -4.8752e-06, 3.1831e-07, -1.1102e-08, 2.9778e-10),
    2: (0.0, -1.5856e-04, 2.3726e-04, -4.021e-05, 3.0563e-06, -1.0675e-07, 1.6054e-09),
    4: (0.0, -5.1948e-04, 3.9923e-06, 2.3191e-05, -4.3309e-06, 2.9184e-07, -7.6636e-09),
    5: (0.0, -1.9101e-03, 5.42e-04, -7.7373e-05, 5.397e-06, -1.8205e-07, 1.1361e-09),
    6: (0.0, -1.5774e-03, 6.7426e-04, -1.6814e-04, 1.8154e-05, -8.6942e-07, 1.4353e-08),
    7: (0.0, -5.7337e-04, -5.6173e-05, -7.694e-05, 1.0757e-05, -3.2489e-07, -1.1529e-08),
    9: (0.0, 7.5788e-03, -4.4558e-04, 1.2394e-04, -1.8523e-05, 1.4494e-06, -3.612e-08),
    10: (-2.5247, -7.0393e-05, 8.2043e-05, 2.3272e-05, -6.8246e-06, 5.5045e-07, -1.2509e-08),
    11: (0.0, -3.9724e-03, 4.6314e-04, -3.5766e-05, -2.4604e-06, 4.3558e-07, -1.4855e-08),
    12: (0.0, -4.6918e-03, 4.8562e-04, -4.7434e-05, 1.5377e-06, 5.501e-08, -3.4205e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
