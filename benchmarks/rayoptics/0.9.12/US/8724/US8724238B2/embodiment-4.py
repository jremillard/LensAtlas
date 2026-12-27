"""US8724238B2/embodiment-4: miniature camera lens, 5 elements, 3.64 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.64 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (1.55, 0.854, (1.544, 55.9)),
    (-2.03, 0.174, None),
    (-1.062, 0.259, (1.64, 23.3)),
    (-3.675, 0.154, None),  # 5
    (-13.676, 0.332, (1.64, 23.3)),
    (-2.169, 0.378, None),
    (-1.206, 0.25, (1.535, 56.3)),
    (-1.397, 0.259, None),
    (-1.752, 0.34, (1.535, 56.3)),  # 10
    (-28.571, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.031166, -7.3068e-02, -1.0074e-02, -2.748e-01, 1.8028e-01, -4.6832e-01, 0.0, 0.0),
    3: (-1.0, -1.9911e-01, -1.2659e-01, 5.2541e-01, -7.2262e-01, 2.5558e-01, 0.0, 0.0),
    4: (-2.2669, -2.7406e-02, 3.8154e-01, -1.4008e-01, -1.8107e-01, 2.1916e-01, 0.0, 0.0),
    5: (-1.2908, -2.3564e-02, 2.3951e-01, -2.4718e-01, -2.2282e-02, -1.2738e-01, 0.0, 0.0),
    6: (-1.0, -2.358e-01, -2.5372e-01, -1.9222e-01, 3.0065e-01, -1.3658e-01, 7.6515e-02, 1.6716e-02),
    7: (-11.791, -2.5103e-02, -2.2861e-01, -1.9899e-02, 5.2153e-02, 3.4492e-01, 0.0, 0.0),
    8: (-1.0254, 1.784e-01, -3.3462e-01, 6.2401e-02, -1.4431e-01, 2.9557e-02, 0.0, 0.0),
    9: (-0.59038, 1.2544e-01, -3.2874e-02, 1.3232e-03, -4.1196e-03, 5.0169e-03, 0.0, 0.0),
    10: (-0.5104, -8.2274e-02, 4.4844e-02, -2.4818e-03, -5.5504e-04, 1.4043e-03, 0.0, 0.0),
    11: (-1.0, -7.2499e-02, -1.1838e-02, 7.0625e-03, -3.8816e-03, 5.1534e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
