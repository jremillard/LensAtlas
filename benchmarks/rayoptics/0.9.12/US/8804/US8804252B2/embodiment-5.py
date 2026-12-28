"""US8804252B2/embodiment-5: miniature camera lens, 4 elements, 1.52 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.52 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.174, None),  # 1: stop
    (0.68472, 0.428, (1.535, 56.3)),
    (7.5758, 0.045, None),
    (1.43279, 0.2, (1.634, 23.8)),
    (0.59599, 0.134, None),  # 5
    (-6.8459, 0.297, (1.535, 56.3)),
    (-0.7745, 0.03, None),
    (1.04738, 0.251, (1.535, 56.3)),
    (0.61071, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.74394, 7.67855e-01, 2.85173e-01, 1.08695e+00, 9.14077e+00, 0.0, 0.0, 0.0),
    3: (-31.0234, -6.12879e-01, -2.42817e+00, 5.31112e+01, -1.97787e+02, 0.0, 0.0, 0.0),
    4: (-43.07, -8.70935e-01, -2.50827e+01, 2.38105e+02, -1.00108e+03, 1.42907e+03, 0.0, 0.0),
    5: (0.197778, -2.07636e+00, -1.74091e+01, 8.77537e+01, -4.2479e+02, 1.05604e+03, 0.0, 0.0),
    6: (1.0, 2.11505e+00, -1.76472e+01, 5.52577e+01, -6.10107e+02, 2.76e+03, 5.26496e+03, -4.12744e+04),
    7: (-1.53228, -8.49836e-01, 2.569e+01, -1.8106e+02, 3.65699e+02, 3.04864e+03, -5.56619e+03, -2.4154e+04),
    8: (-35.7506, -1.39141e+00, -2.91471e-01, 2.73154e+00, 2.52257e+02, -1.82728e+03, 7.65952e+03, -1.61253e+04),
    9: (-0.185267, -4.47183e+00, 1.11808e+01, -1.97633e+01, -3.54937e+01, 1.81577e+02, -3.90419e+01, -6.37895e+02),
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
