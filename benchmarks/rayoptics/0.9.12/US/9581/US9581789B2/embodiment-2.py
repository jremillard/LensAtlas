"""US9581789B2/embodiment-2: miniature camera lens, 5 elements, 6.78 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.78 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.51, 1.241, (1.544, 55.9)),  # 1
    (-5.633, -0.033, None),
    (0.0, 0.162, None),  # 3: stop
    (-4.452, 0.3, (1.65, 21.5)),
    (3.25, 0.355, None),  # 5
    (536.247, 0.453, (1.65, 21.5)),
    (-5.89, 0.052, None),
    (-3.844, 0.525, (1.544, 55.9)),
    (9.608, 0.827, None),
    (-2.54, 1.117, (1.544, 55.9)),  # 10
    (-4.782, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.2845, 2.5092e-01, -2.3675e-01, 2.5124e-01, -1.9415e-01, 9.4743e-02, -2.0697e-02),
    2: (-90.0, -7.7036e-02, 1.3754e-01, -5.5272e-02, -4.6495e-02, 2.5199e-02, -2.4449e-04),
    4: (-31.962, -3.364e-02, 1.5643e-01, 6.169e-01, -2.5667e+00, 3.3597e+00, -1.5803e+00),
    5: (1.373, 1.3005e-01, 8.3933e-02, 1.5222e+00, -5.0496e+00, 7.9896e+00, -5.0837e+00),
    6: (90.0, -7.8775e-02, 3.3494e-01, -4.3181e-01, 8.6293e-01, -6.908e-01, 0.0),
    7: (15.718, -3.8909e-01, 1.5133e+00, -3.6035e+00, 4.7696e+00, -2.4518e+00, 0.0),
    8: (-1.8102, -1.5562e-01, 1.1642e+00, -2.7019e+00, 1.8117e+00, 1.6668e+00, -1.9525e+00),
    9: (86.624, 2.5786e-01, 1.7743e-01, -9.4477e-01, 1.195e+00, -6.7604e-01, 1.3497e-01),
    10: (-7.2613, 1.0686e-02, 7.2757e-02, -4.856e-02, 1.0149e-02, 2.662e-04, -1.199e-04),
    11: (-50.467, -5.4627e-02, 8.3536e-03, 1.3892e-02, -8.9891e-03, 1.959e-03, -1.5119e-04),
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
