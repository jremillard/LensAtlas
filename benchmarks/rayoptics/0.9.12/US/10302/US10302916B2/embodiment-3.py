"""US10302916B2/embodiment-3: miniature camera lens, 4 elements, 3.35 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.35 / 1.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.093, None),  # 1: stop
    (3.176, 0.782, (1.518, 63.5)),
    (-5.959, 0.059, None),
    (0.0, 0.602, None),
    (-3.528, 0.29, (1.66, 20.4)),  # 5
    (-10.072, 0.327, None),
    (-1.279, 0.596, (1.544, 55.9)),
    (-1.315, 0.035, None),
    (1.159, 0.773, (1.544, 55.9)),
    (1.234, 1.0, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-12.792, 3.4463e-02, -4.3445e-02, -5.4711e-03, 1.6594e-02, -1.0628e-02, 2.1684e-06, 0.0),
    3: (4.9381, -2.5544e-02, -3.7956e-02, 2.0276e-02, -9.4654e-03, 1.0425e-03, 3.8306e-07, 0.0),
    5: (5.4835, 5.4975e-03, -2.2711e-01, 3.5699e-01, -3.0168e-01, 1.3683e-01, -2.2916e-02, 0.0),
    6: (-8.4782, 8.5254e-02, -2.0396e-01, 1.1267e-01, 5.6054e-02, -1.131e-01, 5.6141e-02, -9.2784e-03),
    7: (-0.81256, 5.0552e-01, -7.3819e-01, 6.453e-01, -3.1055e-01, 8.4132e-02, -1.0581e-02, 1.6668e-04),
    8: (-0.42846, 1.0973e-01, -2.9879e-01, 5.4602e-01, -5.63e-01, 3.3693e-01, -1.0064e-01, 1.1584e-02),
    9: (-1.914, -1.6131e-01, 9.5357e-02, -3.3332e-02, 5.6737e-03, 4.5887e-05, -1.5183e-04, 1.4215e-05),
    10: (-1.7069, -1.4957e-01, 7.5757e-02, -2.8062e-02, 6.5737e-03, -8.5692e-04, 4.963e-05, -6.7366e-07),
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
