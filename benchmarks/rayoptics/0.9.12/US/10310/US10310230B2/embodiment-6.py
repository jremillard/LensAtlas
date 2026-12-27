"""US10310230B2/embodiment-6: camera lens, 5 elements, 10.51 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 10.51 / 2.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.118, 2.014, (1.545, 56.1)),  # 1
    (-10.333, 0.198, None),
    (-6.091, 0.23, (1.614, 26)),
    (3.972, 0.282, None),
    (0.0, 0.073, None),  # 5: stop
    (3.465, 0.295, (1.671, 19.3)),
    (6.017, 0.123, None),
    (9.505, 2.009, (1.661, 20.3)),
    (5.76, 2.022, None),
    (6.315, 1.827, (1.614, 26)),  # 10
    (6.333, 1.26, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.583, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.11785, -3.2667e-04, 7.6458e-04, -2.8576e-04, 5.5202e-05, -2.6476e-06, 0.0, 0.0),
    2: (-10.0, 1.268e-02, 9.785e-03, -1.2736e-02, 6.4889e-03, -1.5041e-03, 1.2851e-04, 0.0),
    3: (-3.9028, 4.0763e-02, -9.868e-03, 4.8706e-04, 6.5279e-04, 2.2055e-04, -2.185e-04, 3.0972e-05),
    4: (0.26296, 1.7448e-03, -1.2455e-02, 1.8144e-02, -1.016e-02, 3.6552e-03, -8.9821e-04, 9.8123e-05),
    6: (-10.0, -3.8447e-02, 2.1598e-03, 4.0171e-03, -2.2867e-03, 1.8237e-04, 1.559e-04, 0.0),
    7: (-0.056354, -9.2473e-02, 9.3551e-02, -6.4604e-02, 2.4249e-02, -4.7975e-03, 4.878e-04, 0.0),
    8: (3.9838, -4.9885e-02, 8.5703e-02, -6.4017e-02, 2.5575e-02, -5.2139e-03, 4.226e-04, 0.0),
    9: (-10.0, 5.85e-03, 1.2856e-03, 5.5963e-04, -8.8274e-04, 3.4327e-04, -4.7843e-05, 0.0),
    10: (-10.0, -2.802e-03, 5.0362e-04, -3.1551e-05, 5.2696e-06, -3.8339e-07, 0.0, 0.0),
    11: (1.8009, -9.3754e-03, 6.8433e-04, -5.8642e-05, 5.2865e-06, -1.9268e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
