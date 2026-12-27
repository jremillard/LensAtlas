"""US12411312B2/embodiment-5: miniature camera lens, 2 elements, 0.6 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.6 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (0.259, 0.208, (1.641, 19.452)),
    (0.3755, 0.095, None),
    (0.0, 0.03, None),
    (1.9228, 0.197, (1.655, 18.4)),  # 5
    (-1.285, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-1.39715, 5.15938e+00, 1.2878e+03, -1.60422e+05, 1.25021e+07, -6.09499e+08, 1.90982e+10, -3.80944e+11, 4.63087e+12, -3.0781e+13, 8.38553e+13, 0.0),
    3: (-1.52259, 7.09038e+01, -2.87711e+04, 8.32732e+06, -1.44816e+09, 1.60223e+11, -1.14968e+13, 5.32278e+14, -1.53094e+16, 2.48172e+17, -1.72632e+18, 0.0),
    5: (-52.1809, -5.31128e+01, 1.88157e+04, -4.21743e+06, 5.73931e+08, -5.06221e+10, 2.97254e+12, -1.16899e+14, 3.02993e+15, -4.94165e+16, 4.56648e+17, -1.80852e+18),
    6: (-25.2039, 1.86632e+00, -6.24199e+02, 5.85432e+04, -4.01487e+06, 1.75395e+08, -5.00558e+09, 9.3924e+10, -1.14123e+12, 8.54961e+12, -3.52438e+13, 5.89442e+13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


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
