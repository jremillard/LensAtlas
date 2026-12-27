"""US10816779B2/embodiment-5: miniature camera lens, 4 elements, 0.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.0795, 0.2, (1.62, 60.5)),  # 1
    (0.4713, 0.4562, None),
    (0.7418, 0.6898, (1.73, 29)),
    (10.0, 0.3232, None),
    (0.0, 0.03, None),  # 5: stop
    (0.0, 0.2, (1.73, 29)),
    (1000.0, 0.033, None),
    (10.0, 0.5515, (1.62, 60.5)),
    (-0.6939, 0.3483, None),
    (0.0, 0.21, (1.52, 64.2)),  # 10
    (0.0, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.1398, 4.7973e-02, -1.0224e-02, 1.514e-03, -7.3163e-05),
    2: (-0.8628, -8.7995e-01, 6.1362e-01, -4.1191e-01, 6.8569e-02),
    3: (-0.8535, -3.0055e-01, -3.1851e-01, 3.2903e-01, -9.0886e-02),
    4: (0.000000000000018804, -1.0565e-01, 1.0654e-01, -8.5674e-02, 3.4701e-02),
    7: (-0.00015857, -1.3472e+00, 2.202e+01, -1.2231e+02, 2.4478e+02),
    8: (0.00000000000025398, -1.8844e+00, 1.5765e+01, -6.1092e+01, 6.9079e+01),
    9: (0.1353, 4.497e-01, -4.7344e-01, 1.3197e+00, 1.6156e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
