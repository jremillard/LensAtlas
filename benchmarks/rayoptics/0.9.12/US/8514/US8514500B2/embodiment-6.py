"""US8514500B2/embodiment-6: miniature camera lens, 5 elements, 4.2 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.2 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.45465, 0.509, (1.544, 55.9)),  # 1
    (15.9313, -0.007, None),
    (0.0, 0.077, None),  # 3: stop
    (8.3316, 0.25, (1.607, 26.6)),
    (3.1093, 0.856, None),  # 5
    (-0.66087, 0.286, (1.607, 26.6)),
    (-0.77666, 0.05, None),
    (1.77814, 0.462, (1.607, 26.6)),
    (1.19587, 0.21, None),
    (4.345, 1.075, (1.544, 55.9)),  # 10
    (-16.6113, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.538, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.01313, 1.35557e-02, -4.72198e-02, -1.31727e-02, -1.51245e-01, 9.52776e-02, -1.83841e-01, 1.26129e-01),
    2: (-30.0, -1.98987e-01, 5.28793e-02, 3.85979e-02, -9.80546e-02, -4.00823e-02, -4.2353e-02, 1.4307e-01),
    4: (-30.0, -9.66825e-02, 2.16601e-01, 7.43614e-02, -1.10349e-01, 6.54523e-02, 8.43401e-02, -2.18332e-02),
    5: (-13.4042, 1.3133e-01, 9.68137e-02, 1.6608e-01, -3.31201e-01, 2.3955e-01, 2.66093e-01, -9.75437e-02),
    6: (-3.10013, -5.28662e-01, 4.07851e-01, 2.53533e-02, -1.4539e-01, -2.39178e-01, 5.65601e-01, -5.05166e-01),
    7: (-1.90646, -9.63617e-02, -3.28896e-02, 1.25193e-01, 7.55696e-02, -7.36015e-02, -6.723e-02, 4.88982e-02),
    8: (-19.3358, -6.24137e-02, 2.958e-02, -1.20092e-02, 8.95985e-04, 3.28747e-04, 0.0, 0.0),
    9: (-8.49252, -5.57215e-02, 2.17003e-02, -7.27913e-03, 9.82452e-04, 3.44888e-05, -3.29302e-05, 0.0),
    10: (-1.0, -4.92804e-02, 8.55641e-03, -1.4611e-04, -7.1511e-05, -4.37824e-07, -1.54849e-05, 0.0),
    11: (-1.0, -1.2562e-02, -2.90219e-03, 6.33877e-04, 8.73589e-06, -6.90706e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
