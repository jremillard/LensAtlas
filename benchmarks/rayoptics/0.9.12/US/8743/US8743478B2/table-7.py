"""US8743478B2/table-7: miniature camera lens, 5 elements, 4.71 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.71 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.614961, 0.575, (1.544, 55.9)),  # 1
    (-75.802175, 0.082, None),
    (0.0, 0.115, None),  # 3: stop
    (-41.465666, 0.3, (1.634, 23.8)),
    (2.622202, 0.189, None),  # 5
    (-12.279317, 0.755, (1.544, 55.9)),
    (-2.761231, 0.333, None),
    (11.494253, 0.353, (1.607, 26.6)),
    (-52.356021, 0.596, None),
    (-4.528541, 0.94, (1.535, 56.3)),  # 10
    (3.292141, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.377232, -5.2287e-03, 6.96863e-03, -2.65604e-02, 4.52653e-02, -3.33437e-02, 0.0, 0.0),
    2: (20.0, -1.75425e-02, 1.17248e-02, 4.20783e-02, -1.18182e-01, 7.28858e-02, 0.0, 0.0),
    4: (-20.0, -1.21265e-01, 1.55859e-01, -1.90005e-01, 3.92269e-01, -4.44021e-01, 0.0, 0.0),
    5: (2.8342, -1.29426e-01, 9.41042e-02, 7.51996e-03, -3.64954e-02, 3.07005e-01, 0.0, 0.0),
    6: (9.93468, -9.55645e-02, -1.99603e-01, 5.27565e-01, -1.18794e+00, 1.43618e+00, 0.0, 0.0),
    7: (-3.43499, -1.11705e-01, -4.64337e-02, 5.15033e-02, -9.8753e-03, 2.62131e-03, 0.0, 0.0),
    8: (-19.9975, -4.79359e-02, -4.82513e-02, 8.3336e-02, -1.77482e-02, -1.07602e-02, 2.96551e-03, 0.0),
    9: (-19.768, -3.18944e-02, -3.06928e-02, 7.70559e-02, -4.24349e-02, 1.21395e-02, -2.39441e-03, 0.0),
    10: (-18.3019, -2.08847e-01, 3.31188e-02, 1.41605e-02, -3.43286e-03, -4.42682e-03, -1.1033e-03, 8.47509e-04),
    11: (-15.3251, -8.6077e-02, 2.54167e-02, -6.30106e-03, 7.08448e-04, 2.17917e-05, -2.35145e-05, 2.64648e-06),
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
