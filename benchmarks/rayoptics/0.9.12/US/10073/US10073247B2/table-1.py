"""US10073247B2/table-1: wide-angle lens, 5 elements, 1.77 mm, f/1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.77 / 1.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.107, 1.25, (1.963, 20.7)),  # 1
    (2.586, 3.355, None),
    (10.257, 1.106, (1.967, 21)),
    (59.907, 0.677, None),
    (-12.317, 1.968, (1.635, 20.4)),  # 5
    (-3.429, -0.334, None),
    (0.0, 0.434, None),  # 7: stop
    (15.761, 1.596, (1.967, 21)),
    (-7.008, 1.537, (1.509, 64.2)),
    (-13.75, 1.0, None),  # 10
    (0.0, 0.4, (1.509, 64.2)),
    (0.0, 1.807, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.4471, -1.865e-05, -1.2861e-05, -1.3085e-08, 1.3872e-08),
    2: (0.05005, 1.3186e-03, -2.5137e-04, 1.0084e-04, -1.4007e-05),
    5: (30.167, -9.3073e-03, -1.971e-04, -1.1894e-04, -7.4947e-07),
    6: (-0.38383, -1.8649e-03, -3.2601e-04, 2.0147e-05, -5.9894e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9}  # number: front surface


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
