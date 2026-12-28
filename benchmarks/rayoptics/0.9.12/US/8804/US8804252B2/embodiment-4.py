"""US8804252B2/embodiment-4: miniature camera lens, 4 elements, 1.47 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.47 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.74197, 0.457, (1.544, 55.9)),  # 1
    (-5.1968, 0.009, None),
    (0.0, 0.033, None),  # 3: stop
    (1.75963, 0.2, (1.633, 23.4)),
    (0.53643, 0.124, None),  # 5
    (10.7527, 0.299, (1.544, 55.9)),
    (-0.73842, 0.03, None),
    (1.43744, 0.25, (1.544, 55.9)),
    (0.70286, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.03417, 6.83587e-01, 2.04679e-01, -2.35422e-01, 7.4281e+00, 0.0, 0.0, 0.0),
    2: (-55.912, 4.09601e-02, -2.76382e+00, 4.13961e+01, -1.40488e+02, 0.0, 0.0, 0.0),
    4: (-90.0, -5.65197e-01, -2.4185e+01, 2.38185e+02, -9.7321e+02, 1.09552e+03, 0.0, 0.0),
    5: (-0.505815, -3.15885e+00, -1.06163e+01, 3.25438e+01, -3.26891e+02, 9.16636e+02, 0.0, 0.0),
    6: (1.0, 1.04667e+00, -1.86089e+01, 1.15664e+01, -4.53109e+02, 2.76e+03, 5.28496e+03, -4.12744e+04),
    7: (-1.18968, -1.05557e+00, 2.32261e+01, -1.87777e+02, 5.4736e+02, 3.09133e+03, -5.56619e+03, -2.4154e+04),
    8: (-87.5233, -1.69576e+00, -2.14394e+00, 2.26124e+01, 2.80324e+02, -2.0264e+03, 6.87203e+03, -1.367e+04),
    9: (-2.82274, -3.07577e+00, 8.67727e+00, -8.52278e+00, -6.81229e+01, 2.08063e+02, 2.12785e+02, -1.23214e+03),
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
