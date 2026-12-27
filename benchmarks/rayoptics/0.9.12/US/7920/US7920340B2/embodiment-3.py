"""US7920340B2/embodiment-3: miniature camera lens, 4 elements, 5.93 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.93 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (2.02347, 0.868, (1.544, 55.9)),
    (-25.33201, 0.1, None),
    (86.63811, 0.356, (1.632, 23.4)),
    (3.64925, 1.131, None),  # 5
    (-2.28859, 1.378, (1.53, 55.8)),
    (-1.45512, 0.42, None),
    (3.77664, 0.497, (1.53, 55.8)),
    (1.53862, 0.78, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 1.123, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.193392, 2.30707e-03, -4.88276e-03, 4.72661e-03, -4.67879e-03, 0.0, 0.0, 0.0),
    3: (-555.828, -8.75677e-03, -1.25516e-02, 3.05794e-03, -3.91258e-03, 0.0, 0.0, 0.0),
    4: (5485.78, 1.28975e-02, -1.27453e-02, 5.8142e-03, -1.85302e-03, 0.0, 0.0, 0.0),
    5: (2.86059, 2.54139e-02, 4.5441e-03, -1.24823e-03, 4.56754e-03, 0.0, 0.0, 0.0),
    6: (-1.44728, -4.40306e-02, -5.20584e-03, -5.75901e-03, 3.20694e-04, 8.50683e-04, 5.60588e-04, -5.85888e-04),
    7: (-0.781986, 2.84899e-02, -7.80416e-03, 2.47181e-04, 1.38281e-04, 4.70225e-05, 2.9095e-06, -3.3677e-06),
    8: (-55.8153, -2.1064e-02, 3.39559e-03, -1.31038e-04, -1.2913e-05, 1.13744e-07, 1.15668e-07, -5.89772e-09),
    9: (-7.05109, -2.34757e-02, 3.01728e-03, -2.73458e-04, 9.48294e-06, 2.81994e-07, -3.07557e-08, -4.28521e-10),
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
