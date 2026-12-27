"""US10048466B2/embodiment-5: wide-angle lens, 6 elements, 2.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.34 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.818, 0.6, (1.729, 54.5)),  # 1
    (3.46, 10.621, None),
    (-20.274, 2.373, (1.634, 23.8)),
    (-119.178, 0.1, None),
    (5.975, 3.623, (1.847, 23.8)),  # 5
    (4.225, 0.188, None),
    (0.0, 0.1, None),  # 7: stop
    (4.867, 2.004, (1.754, 52.3)),
    (47.132, 0.1, None),
    (4.509, 3.728, (1.62, 60.3)),  # 10
    (-4.065, 0.105, None),
    (-4.66, 0.657, (1.66, 20.4)),
    (24.724, 1.198, None),
    (0.0, 0.85, (1.517, 64.2)),
    (0.0, 1.758, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-20.0, -7.0923e-05, 4.2746e-07, 0.0),
    2: (-0.54472, 3.8703e-05, 4.0392e-06, 0.0),
    3: (-2.1422, 1.1893e-03, 2.5436e-05, -8.0168e-07),
    4: (10.0, 1.3894e-03, 4.0834e-05, -9.1947e-07),
    12: (2.4097, -6.6717e-03, 1.3094e-03, 0.0),
    13: (-20.0, -3.0151e-03, 1.3599e-03, -3.8791e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
