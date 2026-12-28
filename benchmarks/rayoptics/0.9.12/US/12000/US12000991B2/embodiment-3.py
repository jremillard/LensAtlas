"""US12000991B2/embodiment-3: wide-angle lens, 5 elements, 1.72 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.72 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.417, 0.426, (1.536, 55.9)),  # 1
    (0.8685, 0.717, None),
    (1.2576, 0.801, (1.589, 29.3)),
    (2.2302, 0.158, None),
    (0.0, 0.006, None),  # 5: stop
    (2.3781, 0.628, (1.544, 56)),
    (-1.332, 0.013, None),
    (0.0, 0.26, None),
    (-9.6783, 0.332, (1.686, 18.4)),
    (1.906, 0.213, None),  # 10
    (1.0295, 1.117, (1.544, 56)),
    (2.7204, 0.497, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (4.36912, -4.13336e-03, 7.22859e-03, -4.57137e-03, 1.47587e-03, -2.31644e-04, 1.26146e-05, 3.05773e-07, 0.0, 0.0, 0.0),
    2: (-0.886093, -4.65364e-02, -8.21329e-02, 2.12123e-01, -4.09215e-01, 3.83355e-01, -1.89341e-01, 4.81777e-02, -4.89964e-03, 0.0, 0.0),
    3: (-3.61642, 2.71902e-02, -8.2125e-02, -4.52128e-01, 7.71248e-01, -4.42913e-01, 8.89325e-02, 0.0, 0.0, 0.0, 0.0),
    4: (12.7035, -1.0544e-01, -1.10893e-01, -1.11066e-01, 4.29582e+00, -8.35028e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (1.50864, -4.07341e-03, 1.57189e-01, -1.03518e+00, 1.39608e+00, -1.7986e+00, 9.31117e-01, 0.0, 0.0, 0.0, 0.0),
    7: (1.99182, -1.35881e-01, -8.33697e-01, 8.73664e+00, -4.63626e+01, 1.32994e+02, -1.94105e+02, 1.14412e+02, 0.0, 0.0, 0.0),
    9: (0.0, -1.24877e+00, 5.81588e+00, -3.58921e+01, 1.58108e+02, -5.29546e+02, 1.2386e+03, -1.84463e+03, 1.48629e+03, -4.59723e+02, 0.0),
    10: (-80.3733, -6.45227e-01, 1.69893e+00, -3.58721e+00, 4.76468e+00, -3.81742e+00, 1.67854e+00, -3.0403e-01, 0.0, 0.0, 0.0),
    11: (-10.2308, -1.30477e-01, 1.97781e-01, -1.76435e-01, 9.70443e-02, -3.38305e-02, 7.41622e-03, -9.83201e-04, 7.16502e-05, -2.19509e-06, 0.0),
    12: (-1.0, -1.37713e-01, 7.1965e-02, -2.26415e-02, 4.51696e-03, -1.31025e-03, 5.52492e-04, -1.47909e-04, 2.13588e-05, -1.56208e-06, 4.5598e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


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
