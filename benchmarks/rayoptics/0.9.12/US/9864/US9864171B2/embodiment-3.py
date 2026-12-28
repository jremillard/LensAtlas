"""US9864171B2/embodiment-3: miniature camera lens, 5 elements, 6 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.624, 0.8, (1.544, 55.9)),  # 1
    (77.658, 0.086, None),
    (0.0, 0.083, None),  # 3: stop
    (14.237, 0.2, (1.65, 21.4)),
    (4.143, 0.235, None),  # 5
    (-173.067, 0.8, (1.639, 23.5)),
    (6.723, 1.146, None),
    (-85.231, 0.468, (1.544, 55.9)),
    (2.912, 0.081, None),
    (8.008, 0.695, (1.639, 23.5)),  # 10
    (-62.589, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2496, 1.3674e-03, 6.7335e-03, -1.7916e-03, -5.1486e-04, 9.8719e-04, 0.0, 0.0),
    2: (90.0, -9.2159e-02, 2.2742e-01, -2.2772e-01, 1.0353e-01, -9.1616e-03, -5.1249e-03, 0.0),
    4: (-19.22, -2.7626e-01, 9.2892e-01, -1.2663e+00, 9.7071e-01, -3.7271e-01, 4.082e-02, 0.0),
    5: (0.1713, -2.668e-01, 9.5716e-01, -1.3365e+00, 1.1905e+00, -4.6229e-01, 0.0, 0.0),
    6: (51.0, -9.2617e-02, 8.0719e-02, 2.5772e-01, -6.1637e-01, 6.0925e-01, -2.3486e-01, 0.0),
    7: (39.268, -3.1413e-02, 2.0919e-02, 5.0987e-02, -1.1699e-01, 1.1701e-01, -5.2777e-02, 0.0),
    8: (-90.0, -1.4823e-01, -6.3698e-02, 5.3188e-02, -1.0236e-02, 1.3216e-04, 2.7646e-04, -9.8233e-04),
    9: (-0.77373, -1.5192e-01, 3.4122e-03, 4.2224e-02, -3.0335e-02, 1.0053e-02, -1.617e-03, 7.813e-05),
    10: (-61.431, -9.782e-02, 9.4294e-02, -4.8953e-02, 1.2852e-02, -2.1264e-03, 2.0234e-04, -1.6131e-05),
    11: (69.783, -9.2366e-02, 6.2462e-02, -2.2541e-02, 3.6325e-03, -2.7821e-04, -1.5334e-06, 1.3966e-06),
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
