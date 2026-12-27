"""US11467377B2/embodiment-4: miniature camera lens, 4 elements, 1.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (0.784336281, 0.247, (1.535, 56.27)),
    (-393.9262737, 0.025, None),
    (0.0, 0.117, None),
    (-1.101407874, 0.263, (1.535, 56.27)),  # 5
    (-0.399426327, 0.068, None),
    (-0.23133124, 0.17, (1.642, 22.46)),
    (-0.347009161, 0.025, None),
    (0.498327622, 0.17, (1.642, 22.46)),
    (0.389238689, 0.175, None),  # 10
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.020827, 5.627056e-02, 5.057071e+00, -2.014915e+02, 3.840518e+03, -4.289195e+04, 2.546353e+05, -6.403435e+05),
    3: (-0.000003038257, -5.697717e-01, 8.5115e+00, -2.838089e+02, 3.991369e+03, -3.514359e+04, 1.673683e+05, -3.92076e+05),
    5: (-17.03173, -2.752503e+00, 1.335006e+01, -3.158938e+02, 5.422582e+03, -6.95513e+04, 4.700972e+05, -1.429321e+06),
    6: (-1.800217, 3.705009e+00, -4.848739e+01, 4.481381e+00, 4.724044e+03, -4.455505e+04, 1.748318e+05, -2.666417e+05),
    7: (-2.803791, 7.040642e+00, -2.032034e+02, 2.379889e+03, -1.550812e+04, 6.358438e+04, -1.500607e+05, 1.502723e+05),
    8: (-0.8721218, 8.194044e+00, -1.293267e+02, 1.29422e+03, -8.096744e+03, 3.313582e+04, -7.948195e+04, 8.738322e+04),
    9: (-13.27939, 2.247202e+00, -1.576761e+02, 2.092105e+03, -1.495706e+04, 6.122017e+04, -1.350593e+05, 1.237298e+05),
    10: (-2.656881, -7.433225e+00, 4.487536e+01, -1.766633e+02, 4.017896e+02, -4.61422e+02, 1.239455e+02, 1.227822e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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
