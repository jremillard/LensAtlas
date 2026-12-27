"""US10634873B2/embodiment-4: wide-angle lens, 4 elements, 1.59 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.59 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.242, 0.365, (1.641, 19.5)),  # 1
    (1.073, 0.207, None),
    (0.0, 0.053, None),  # 3: stop
    (-2.958, 0.397, (1.641, 19.5)),
    (-1.04, 0.772, None),  # 5
    (-0.813, 0.531, (1.641, 19.5)),
    (-0.604, 0.01, None),
    (1.278, 0.555, (1.641, 19.5)),
    (0.753, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.60399, 2.4218e-01, 3.6557e-01, -4.3131e-01, 1.269e+00, 0.0, 0.0, 0.0),
    2: (-5.0265, 1.0636e+00, 2.2335e+00, -1.1485e+01, 5.609e+01, 0.0, 0.0, 0.0),
    4: (12.585, -1.5753e-01, -1.9142e+00, 1.6396e+01, -9.1465e+01, 1.3354e+02, 0.0, 0.0),
    5: (-12.856, -1.4941e+00, 2.9042e+00, 2.7618e+00, -8.8844e+01, 3.2034e+02, -4.1379e+02, 0.0),
    6: (-0.54814, 2.2866e-01, -3.2073e-01, -8.2726e-01, 2.5898e+00, -2.0211e+00, 6.6296e-01, 0.0),
    7: (-1.1315, 3.0196e-01, -1.2726e+00, 2.6891e+00, -4.1102e+00, 3.3323e+00, -9.5129e-01, 0.0),
    8: (-1.8645, -4.8631e-02, -7.5137e-02, 9.5695e-02, -5.1304e-02, 1.212e-02, -1.004e-03, 0.0),
    9: (-6.8699, 4.3969e-02, -2.0916e-01, 2.0274e-01, -1.1586e-01, 4.1039e-02, -8.4306e-03, 7.5589e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
