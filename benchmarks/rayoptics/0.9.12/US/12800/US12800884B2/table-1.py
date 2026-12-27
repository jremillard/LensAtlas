"""US12800884B2/table-1: camera lens, 3 elements, 18.532 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 18.532 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0, 1.5, (1.535, 55.73)),  # 1
    (25.0, 1.0, None),
    (0.0, 3.0, (1.717, 29.5)),
    (0.0, 3.2, (1.717, 29.5)),
    (0.0, 2.5, None),  # 5
    (-90.8444, 1.0, (1.544, 55.99)),
    (-6.921, 0.7, None),  # 7: stop
    (-5.3215, 1.0, (1.639, 23.49)),
    (-8.6124, 10.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 1.5386, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.404e-05, -8.8602e-07, -1.289e-08, 0.0),
    2: (0.0, 4.2349e-05, 8.1645e-07, 1.0517e-08, 0.0),
    6: (0.0, -4.7277e-05, 8.3687e-06, 1.2894e-06, -9.2948e-08),
    7: (0.0, 1.8401e-05, -1.0595e-05, -1.32e-06, 2.7045e-07),
    8: (0.0, -3.2635e-06, 1.2979e-05, 1.6545e-06, -4.161e-07),
    9: (0.0, 1.1093e-05, -7.9085e-06, -2.8644e-07, 4.7632e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 6, 3: 8}  # number: front surface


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
