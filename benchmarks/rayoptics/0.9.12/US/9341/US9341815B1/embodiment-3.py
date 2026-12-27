"""US9341815B1/embodiment-3: miniature camera lens, 3 elements, 2.14 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.14 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.301, 0.43, (1.544, 55.9)),  # 1
    (-2.851, 0.017, None),
    (0.0, 0.622, None),  # 3: stop
    (-0.791, 0.4, (1.544, 55.9)),
    (-0.396, 0.105, None),  # 5
    (54.326, 0.27, (1.544, 55.9)),
    (0.547, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.2309, -2.0989e-01, -1.3416e-01, -3.872e-01, 0.0, 0.0, 0.0, 0.0),
    2: (-5.1604, -3.1211e-01, 1.9459e-01, -1.6843e+00, 3.6738e+00, 0.0, 0.0, 0.0),
    4: (-2.1369, -4.0996e-01, -3.9735e+00, 8.2354e+00, 2.4921e+01, 1.1817e+02, -6.8028e+02, 7.2786e+02),
    5: (-1.8711, 6.6916e-01, -1.1643e+01, 7.0137e+01, -2.9901e+02, 7.9971e+02, -1.0639e+03, 5.3735e+02),
    6: (-87.5, -2.0471e-01, -1.0691e+00, 4.5319e+00, -7.7897e+00, 6.8714e+00, -3.0303e+00, 5.2993e-01),
    7: (-7.8929, -4.5973e-01, 5.7982e-01, -5.5505e-01, 3.101e-01, -8.8307e-02, -1.9287e-04, 4.4213e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
