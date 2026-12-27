"""US8780466B2/embodiment-2: miniature camera lens, 5 elements, 2.15 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.15 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.459, 0.354, (1.544, 55.9)),  # 1
    (4.352, 0.021, None),
    (0.0, 0.155, None),  # 3: stop
    (1.505, 0.22, (1.64, 23.3)),
    (1.083, 0.175, None),  # 5
    (39.531, 0.565, (1.544, 55.9)),
    (-0.828, 0.179, None),
    (-0.405, 0.27, (1.64, 23.3)),
    (-0.7, 0.05, None),
    (0.675, 0.413, (1.544, 55.9)),  # 10
    (0.697, 0.45, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.62192, -2.9742e-02, 2.6533e-01, -1.5283e+00, 3.853e+00, -5.5945e+00, 8.5519e-02, 0.0),
    2: (-20.0, -4.8158e-01, 7.1396e-01, -3.2923e-01, -6.6338e+00, 1.1145e+01, -1.2268e-01, 0.0),
    4: (-16.062, -7.1867e-01, -4.9176e-01, 1.1025e+00, -1.4214e+00, -3.5607e+00, 7.8495e-02, 0.0),
    5: (-4.4827, -7.0118e-01, 2.6721e-01, 5.8664e-02, -4.155e-01, -2.5957e+00, 1.2022e+00, 0.0),
    6: (3.0, -2.2049e-01, -2.2309e-01, -6.9893e-01, 1.4619e+00, 1.9991e+00, -5.5296e+00, -1.818e+00),
    7: (-0.43019, -4.1581e-02, 6.2816e-02, -6.2561e-01, 4.4269e-01, 2.2883e+00, -1.438e+00, 0.0),
    8: (-2.6255, -3.7304e-01, -2.9473e-01, 1.2909e+00, -1.7665e+00, 7.5144e-01, 2.1889e+00, -1.332e+00),
    9: (-0.80209, 5.3442e-01, -5.82e-01, 2.7485e-01, 2.4143e-01, -1.8962e-01, -1.668e-01, 2.5583e-01),
    10: (-4.5587, -1.4983e-01, -2.4688e-02, -1.6952e-02, 4.0204e-02, -8.7455e-03, -1.7185e-04, 1.1246e-04),
    11: (-3.4835, -1.3912e-01, 1.7041e-02, -1.3492e-02, 1.2988e-02, -8.0565e-03, 2.4015e-03, 0.0),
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
