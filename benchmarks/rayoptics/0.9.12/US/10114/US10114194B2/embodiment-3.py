"""US10114194B2/embodiment-3: miniature camera lens, 3 elements, 0.967 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 0.967 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (1.149364832, 0.483, (1.545, 55.99)),
    (-0.567899584, 0.139, None),
    (0.0, 0.0, None),
    (-0.209076778, 0.177, (1.643, 22.47)),  # 5
    (-0.383313533, 0.023, None),
    (0.617142404, 0.476, (1.545, 55.99)),
    (1.833755718, 0.163, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.095, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.553083, -4.647532e-01, 3.794284e+00, -3.909617e+02, 9.477053e+03, -4.120078e+04, -1.331595e+06, 1.191308e+07),
    3: (-0.429466, 1.141386e+00, -1.137661e+02, 2.529425e+03, -3.366505e+04, 2.801816e+05, -1.293165e+06, 2.469069e+06),
    5: (-0.8619843, 1.228677e+01, -2.237222e+02, 3.514219e+03, -2.470105e+04, 8.224834e+04, -1.108675e+05, 3.623981e+04),
    6: (-0.701704, 2.927896e+00, -4.018216e+01, 4.122324e+02, -1.239024e+03, 5.154358e+02, 5.973147e+02, 5.545968e+03),
    7: (-7.542044, 2.424297e-01, -9.864433e+00, 5.444734e+01, -1.556839e+02, 1.314751e+02, 3.188239e+02, -6.151683e+02),
    8: (0.8137776, 1.292947e+00, -9.683351e+00, 3.028484e+01, -5.844136e+01, 6.882955e+01, -4.514124e+01, 1.251737e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7}  # number: front surface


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
