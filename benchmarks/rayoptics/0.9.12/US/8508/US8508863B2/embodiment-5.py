"""US8508863B2/embodiment-5: miniature camera lens, 4 elements, 4.53 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.53 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.066, None),  # 1: stop
    (7.5209, 1.318, (1.544, 55.9)),
    (-3.6401, 0.654, None),
    (-3.4001, 0.464, (1.633, 23.4)),
    (-24.948, 0.448, None),  # 5
    (-3.5201, 1.364, (1.544, 55.9)),
    (-1.29489, 0.165, None),
    (1.29544, 0.458, (1.633, 23.4)),
    (0.80659, 1.4, None),
    (0.0, 0.7, (1.516, 64.1)),  # 10
    (0.0, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.65421e-02, -5.50289e-03, 1.31926e-03, -1.82771e-03, 5.58968e-06, 0.0, 0.0),
    3: (2.95947, -1.94576e-02, -5.09766e-03, 4.19793e-03, -8.63245e-04, 3.65548e-05, 0.0, 0.0),
    4: (-0.368387, -7.41305e-02, 9.58616e-03, 5.30607e-03, -8.3904e-04, -8.71621e-06, 0.0, 0.0),
    5: (-1.0, -4.15062e-02, 1.18259e-02, -1.23706e-03, -1.40272e-04, 3.65047e-05, 0.0, 0.0),
    6: (-1.47153, 4.51132e-02, -4.95874e-02, 3.4097e-02, -1.56743e-02, 4.33836e-03, -6.55428e-04, 4.16042e-05),
    7: (-2.96373, -2.80401e-02, 9.83752e-04, 4.94203e-04, -1.06076e-04, -9.91701e-07, 2.22915e-06, 0.0),
    8: (-3.35428, -1.17165e-02, 2.26173e-04, 1.27366e-04, -1.62719e-06, -8.99993e-06, 1.59851e-06, -9.12823e-08),
    9: (-2.79229, -1.55523e-02, 1.53297e-03, 8.88517e-05, -7.82841e-05, 1.30724e-05, -1.00108e-06, 2.89348e-08),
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
