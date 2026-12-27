"""US8675289B2/embodiment-1: miniature camera lens, 5 elements, 2.91 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.91 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.138, None),  # 1: stop
    (1.39656, 0.424, (1.544, 55.9)),
    (5.4924, 0.186, None),
    (5.2616, 0.24, (1.64, 23.3)),
    (1.89936, 0.111, None),  # 5
    (10.7709, 0.439, (1.544, 55.9)),
    (-1.47712, 0.362, None),
    (-0.59072, 0.26, (1.64, 23.3)),
    (-0.79137, 0.068, None),
    (1.98857, 0.91, (1.544, 55.9)),  # 10
    (1.30021, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.186826, -6.4505e-03, 8.6793e-02, -3.88475e-01, 7.99259e-01, -1.10184e+00, 8.55184e-02, 0.0),
    3: (16.5184, -1.78855e-01, 1.06317e-01, -4.07282e-01, -1.69731e-01, 2.45857e-02, -1.22676e-01, 0.0),
    4: (-66.959, -5.4523e-01, 6.90632e-01, -1.69563e+00, 1.18784e+00, -4.66058e-02, 7.84948e-02, 0.0),
    5: (-16.5136, -2.73597e-01, 3.77405e-01, -5.27142e-01, 6.10106e-02, -3.73841e-02, 1.5283e-02, 0.0),
    6: (-78.7999, -1.99372e-01, 5.67877e-02, 5.70555e-01, -3.82549e-01, -1.70491e+00, 2.94968e+00, -1.818e+00),
    7: (1.37305, 5.78712e-03, -7.34593e-03, 1.1399e-01, 6.62557e-01, -5.25303e-01, -2.83927e-05, 0.0),
    8: (-2.41951, 9.10317e-02, -7.80031e-01, 1.39546e+00, -1.17401e+00, 1.89653e-01, 4.02431e-01, -4.23905e-01),
    9: (-0.712133, 4.06938e-01, -3.68698e-01, 1.27351e-01, 2.16695e-01, -1.22077e-01, -1.53401e-01, 1.28551e-01),
    10: (-20.289, -2.30571e-01, 9.09053e-02, -5.07597e-02, 1.3432e-02, 5.9095e-03, -3.18694e-04, -7.25606e-04),
    11: (-7.17058, -8.37357e-02, 3.99842e-02, -1.969e-02, 5.76265e-03, -9.74145e-04, 7.55284e-05, 0.0),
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
