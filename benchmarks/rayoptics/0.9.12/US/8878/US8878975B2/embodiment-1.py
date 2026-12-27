"""US8878975B2/embodiment-1: miniature camera lens, 4 elements, 3.52 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.52 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.29295, 0.557, (1.544, 55.9)),  # 1
    (-13.9598, -0.006, None),
    (0.0, 0.04, None),  # 3: stop
    (-4.5587, 0.262, (1.65, 21.4)),
    (14.8206, 0.464, None),  # 5
    (-2.38817, 1.051, (1.544, 55.9)),
    (-1.08741, 0.454, None),
    (-3.6997, 0.33, (1.544, 55.9)),
    (1.62244, 0.5, None),
    (0.0, 0.11, (1.517, 64.2)),  # 10
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.62331, 9.30866e-03, -6.2981e-02, 4.82118e-02, -2.85265e-01, 0.0, 0.0, 0.0),
    2: (1.0, -5.81695e-02, -2.50483e-02, -2.17803e-01, 1.51411e-01, 0.0, 0.0, 0.0),
    4: (-43.3362, 1.82683e-01, -1.09737e-02, 1.58387e-02, 4.09189e-02, 5.4654e-02, 0.0, 0.0),
    5: (50.0, 3.4293e-01, -5.67721e-02, 2.25913e-01, 0.0, 0.0, 0.0, 0.0),
    6: (2.81613, -1.85021e-02, -1.00809e-02, -5.60803e-02, -2.52106e-01, 4.31401e-01, -5.29574e-02, -3.44417e-01),
    7: (-4.06748, -1.48166e-01, 1.0901e-01, -4.08772e-02, -1.28233e-02, 1.02305e-02, 2.08439e-03, -1.89201e-03),
    8: (1.04647, -7.22113e-02, 3.04849e-02, -1.8333e-03, -5.23816e-04, -1.20641e-04, 4.45191e-05, -1.52191e-06),
    9: (-10.8003, -7.37793e-02, 2.9347e-02, -8.53251e-03, 1.31579e-03, -2.91718e-05, -1.88008e-05, 1.70109e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
