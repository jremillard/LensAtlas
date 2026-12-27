"""US8570667B2/table-13: miniature camera lens, 3 elements, 4.24 mm, f/3.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.24 / 3.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.057, None),  # 1: stop
    (-36.0359, 1.452, (1.544, 55.9)),
    (-1.6106, 0.887, None),
    (-0.50568, 0.376, (1.65, 21.4)),
    (-1.01741, 0.1, None),  # 5
    (2.25027, 1.161, (1.535, 56.3)),
    (-4.8579, 1.4, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.532, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -4.25627e-02, -4.48181e-02, 3.29407e-01, -1.05283e+00, 1.19598e+00, -3.73472e-01, 0.0),
    3: (-0.919965, -1.71384e-02, -1.98792e-02, -7.94133e-03, 2.91935e-02, 4.02167e-02, -7.72967e-02, 2.85566e-02),
    4: (-1.72311, -3.84307e-02, 2.75338e-02, 5.10348e-03, 1.2585e-02, -8.79619e-03, -7.00534e-04, 0.0),
    5: (-2.94595, -1.987e-02, 9.95096e-03, -4.08192e-03, 1.33015e-03, 5.69771e-04, -3.27449e-04, 0.0),
    6: (-14.2975, 1.1224e-02, -9.05844e-04, -3.10137e-04, -9.41985e-05, 2.28896e-05, -2.79117e-06, 0.0),
    7: (0.0, 4.55902e-02, -3.59648e-03, -9.05106e-05, -1.80965e-04, 4.11992e-05, -2.45088e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
