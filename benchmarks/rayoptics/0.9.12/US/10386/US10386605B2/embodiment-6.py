"""US10386605B2/embodiment-6: miniature camera lens, 5 elements, 9.99 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.99 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.66, 20.4)),  # 1
    (0.0, 1.015, None),
    (0.0, -0.715, None),  # 3: stop
    (2.609, 2.365, (1.544, 55.9)),
    (-207.479, 0.369, None),  # 5
    (-2.261, 0.4, (1.66, 20.4)),
    (-6.409, 0.162, None),
    (9.673, 0.498, (1.66, 20.4)),
    (-18.035, 0.373, None),
    (-1.998, 0.5, (1.66, 20.4)),  # 10
    (-2.744, 0.062, None),
    (53.262, 0.4, (1.544, 55.9)),
    (14.668, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2, None),  # 15
    (0.0, 5.1, (1.544, 55.9)),
    (0.0, 0.596, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.34417, -2.3366e-03, -6.3911e-05, -2.4564e-04, 6.2732e-05, -1.2454e-05, 0.0),
    5: (-99.0, 2.3148e-02, -4.5544e-03, -7.7864e-03, 6.7844e-03, -1.4899e-03, 0.0),
    6: (-14.12, 1.0681e-01, -1.2681e-01, 7.2326e-02, -1.7649e-02, 1.0804e-03, 0.0),
    7: (-56.125, 3.2173e-01, -4.7007e-01, 4.212e-01, -2.5563e-01, 9.7661e-02, -1.6417e-02),
    8: (28.852, 1.2921e-01, -3.4199e-01, 3.6096e-01, -2.5234e-01, 1.0623e-01, -1.8299e-02),
    9: (38.268, 3.6688e-03, -1.0435e-01, 1.0862e-01, -2.7259e-02, -9.4132e-03, 4.7471e-03),
    10: (-3.3411, 6.1062e-02, -1.3799e-01, 2.0638e-01, -1.3279e-01, 3.8403e-02, -4.2489e-03),
    11: (-2.4406, 3.1336e-02, -1.3345e-02, 2.352e-02, -2.1049e-02, 8.3481e-03, -1.278e-03),
    12: (89.439, -1.4747e-01, 1.1362e-01, -1.0036e-01, 4.892e-02, -9.962e-03, 6.6191e-04),
    13: (72.024, -1.1185e-01, 6.6739e-02, -4.9355e-02, 2.3994e-02, -6.1131e-03, 6.3677e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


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
