"""US8358475B2/embodiment-3: miniature camera lens, 4 elements, 4.19 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.19 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.02275, 0.572, (1.544, 55.9)),
    (3.6029, 0.05, None),
    (2.77666, 0.25, (1.544, 55.9)),
    (4.4806, 1.057, None),  # 5
    (-0.90105, 0.338, (1.544, 55.9)),
    (-0.98407, 0.05, None),
    (1.55736, 0.696, (1.544, 55.9)),
    (1.36541, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.738, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.47712, -1.49048e-02, -3.20996e-02, 1.36434e-01, -5.1064e-01, 5.44939e-01, -4.20719e-02, -2.26134e-01),
    3: (9.38163, -5.67165e-01, 1.81429e-01, 3.07315e-01, -2.13971e-01, 4.01318e-03, -3.26507e-01, 2.5861e-01),
    4: (5.69226, -5.88645e-01, -3.27211e-02, 1.012e+00, -6.34371e-01, -1.63857e-01, -3.33703e-01, 4.66632e-01),
    5: (-1.0, -7.14341e-02, -1.2343e-01, 5.56557e-01, -6.16812e-01, 2.50333e-01, -1.35918e-01, 9.60285e-02),
    6: (-6.45318, -4.5313e-01, 5.54257e-01, -5.5794e-01, 3.86017e-01, -9.59618e-02, 7.63474e-04, -2.01763e-02),
    7: (-0.770413, -1.40595e-02, 1.2231e-01, -1.38231e-01, 1.22297e-01, 3.01829e-03, -3.98952e-02, 1.16151e-02),
    8: (-15.4699, -5.98206e-02, 2.8257e-02, -1.0373e-02, 1.0926e-03, 2.11143e-04, -3.50931e-05, -4.70123e-07),
    9: (-7.49092, -6.42043e-02, 2.3909e-02, -7.23526e-03, 9.42809e-04, 7.46338e-07, -1.43131e-05, 1.05971e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
