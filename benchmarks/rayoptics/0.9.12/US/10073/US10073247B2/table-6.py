"""US10073247B2/table-6: wide-angle lens, 5 elements, 2.28 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.28 / 1.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-26.473, 1.0, (1.508, 64.1)),  # 1
    (2.483, 1.191, None),
    (4.354, 0.925, (1.616, 23.5)),
    (3.169, 0.62, None),
    (-17.827, 1.812, (1.616, 23.5)),  # 5
    (-2.174, -0.528, None),
    (0.0, 0.628, None),  # 7: stop
    (10.229, 2.716, (1.816, 23.8)),
    (-3.438, 0.055, None),
    (-3.274, 1.078, (1.559, 56.4)),  # 10
    (-76.241, 1.0, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 1.097, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.61928, -9.6099e-03, -2.2161e-03, 6.3765e-04, -1.1988e-04, -1.1401e-14),
    4: (4.5448, -1.5886e-02, -4.5856e-03, 1.0682e-03, -7.2912e-04, 0.0),
    5: (-1.0, -2.3955e-02, -1.9071e-03, -2.5136e-03, 1.5687e-04, -1.1465e-14),
    6: (0.12057, 6.598e-04, -9.3239e-04, 4.3725e-04, -1.6067e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
