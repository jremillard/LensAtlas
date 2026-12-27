"""US10459199B2/embodiment-5: wide-angle lens, 5 elements, 1.48 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.48 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (12.642, 0.749, (1.73, 54.7)),
    (2.753, 2.265, None),
    (-5.874, 2.373, (1.64, 24)),
    (-3.201, 0.742, None),  # 5
    (0.0, 0.146, None),  # 6: stop
    (4.097, 1.305, (1.544, 56)),
    (-1.383, 0.202, None),
    (-0.573, 0.422, (1.64, 24)),
    (-1.463, 0.066, None),  # 10
    (1.564, 0.953, (1.544, 56)),
    (-9.069, 0.861, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.788, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.16688, 1.7803e-03, -5.5267e-04, 6.9503e-05, 2.8941e-07, -2.5004e-07, -4.6159e-08),
    5: (-7.4341, -7.2186e-03, 1.4539e-03, -1.6548e-04, -1.6458e-05, 2.2013e-06, 3.2381e-07),
    7: (-45.587, 8.9907e-02, -1.1772e-01, 1.3032e-01, -1.6582e-01, 4.1379e-02, -1.4072e-02),
    8: (-2.2589, -1.5762e-01, 5.7187e-02, -5.37e-02, 1.2545e-02, 4.8024e-04, -7.8534e-04),
    9: (-2.3723, -1.7358e-01, 2.289e-01, -1.5397e-01, 3.7962e-02, 8.4236e-03, 6.2053e-04),
    10: (-10.18, -1.3594e-02, 3.3268e-02, -2.4647e-03, 2.9198e-03, -1.3962e-03, 1.8876e-04),
    11: (-5.0096, -2.7651e-03, 1.1251e-02, -6.3594e-03, 9.5113e-04, -1.8407e-05, -7.2725e-07),
    12: (14.892, 7.1775e-02, -1.7605e-02, 5.1806e-04, -6.8488e-06, 3.5491e-05, -2.805e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
