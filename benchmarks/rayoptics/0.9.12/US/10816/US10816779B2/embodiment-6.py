"""US10816779B2/embodiment-6: miniature camera lens, 4 elements, 0.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.65 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.6117, 0.2, (1.62, 60.5)),  # 1
    (0.4687, 0.502, None),
    (0.6956, 0.5943, (1.73, 29)),
    (4.7763, 0.3333, None),
    (0.0, 0.03, None),  # 5: stop
    (43.0572, 0.2372, (1.73, 29)),
    (-10.9193, 0.0557, None),
    (7.0897, 0.5349, (1.62, 60.5)),
    (-0.7361, 0.2435, None),
    (0.0, 0.21, (1.52, 64.2)),  # 10
    (0.0, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.0000000000000021259, 4.7397e-02, -1.0056e-02, 1.4271e-03, -7.2624e-05, 0.0),
    2: (-0.8634, -9.2742e-01, 7.0425e-01, -4.7675e-01, 7.8567e-02, 0.0),
    3: (-0.8702, -2.8921e-01, -3.4703e-01, 3.0841e-01, -7.2107e-02, 0.0),
    4: (-3.1433, -1.9191e-01, 2.5841e-01, -2.4593e-01, 9.1735e-02, 0.0),
    6: (-10.0, -2.6681e-01, 1.3666e+00, -5.4627e+01, 4.919e+02, -1.5904e-12),
    7: (-0.00000000000011898, -8.5171e-01, 9.4886e+00, -3.0552e+01, 2.6412e+01, 0.0),
    8: (-0.0000000000000019189, -1.3381e+00, 5.333e+00, 2.0469e-01, -2.211e+01, 0.0),
    9: (0.1245, 3.2926e-01, 4.8221e-01, -4.2387e+00, 1.124e+01, 0.0),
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
