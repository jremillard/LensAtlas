"""US9671592B2/embodiment-4: miniature camera lens, 5 elements, 2.949 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.949 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.142381, None),  # 1: stop
    (1.91908, 0.302344, (1.565, 54.5)),
    (4.87582, 0.301678, None),
    (-10.9479, 0.463966, (1.565, 58)),
    (-13.7769, 0.0615, None),  # 5
    (3.83783, 0.2, (1.65, 21.4)),
    (9.57163, 0.370337, None),
    (-2.01627, 1.285708, (1.565, 58)),
    (-0.8499, 0.05, None),
    (2.59911, 0.587286, (1.632, 23.4)),  # 10
    (0.79879, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.338295, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-14.211949, 2.42647e-01, -3.22098e-01, 3.34837e-01, -2.31586e-01, 6.02349e-10, 1.92128e-08),
    3: (9.176666, -2.05817e-02, -9.42406e-02, 1.78477e-01, -4.22825e-01, 2.57483e-01, -2.25653e-08),
    4: (-50.0, -5.24405e-02, -1.33408e-01, 1.81674e-01, -2.69281e-01, -3.0893e-09, 1.48799e-08),
    5: (50.0, -4.45665e-01, 4.95409e-01, -9.23166e-01, 8.52543e-01, -3.60627e-01, -6.82102e-10),
    6: (-48.10239, -3.87259e-01, 1.31949e-01, -3.95842e-02, -6.13889e-01, 5.24478e-01, -1.61505e-02),
    7: (-50.0, -1.59142e-01, 4.36712e-02, 3.39187e-02, -1.06632e-01, 4.17725e-02, 1.22911e-02),
    8: (1.452197, -7.42195e-02, 4.2057e-02, 2.13734e-02, 1.84734e-01, -2.64744e-01, 9.65401e-02),
    9: (-2.35283, -8.8353e-02, 1.20653e-02, -4.02883e-03, 1.28522e-03, -2.70673e-05, 3.21213e-05),
    10: (-50.0, -2.65408e-02, 6.71431e-03, -6.17951e-03, 2.07124e-03, -2.83773e-04, 1.16294e-05),
    11: (-5.052214, -2.53007e-02, 3.76908e-03, -5.44226e-04, 1.60264e-05, 3.90835e-06, -3.23128e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
