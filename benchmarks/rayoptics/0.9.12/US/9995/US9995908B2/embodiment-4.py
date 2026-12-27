"""US9995908B2/embodiment-4: miniature camera lens, 4 elements, 3.44 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.44 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.207, None),  # 1: stop
    (1.481, 0.582, (1.544, 55.9)),
    (6.324, 0.055, None),
    (0.0, 0.316, None),
    (-2.114, 0.353, (1.66, 20.4)),  # 5
    (-5.549, 0.202, None),
    (1.702, 0.315, (1.544, 55.9)),
    (3.484, 0.735, None),
    (1.255, 0.447, (1.544, 55.9)),
    (0.953, 0.5, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.177, 1.7171e-02, 7.6271e-02, -2.2748e-01, 7.7852e-02, 2.6046e-01, -3.3094e-01, 0.0),
    3: (52.984, -6.848e-02, -5.6463e-01, 2.2193e+00, -6.0792e+00, 7.9743e+00, -4.1403e+00, 0.0),
    5: (-36.517, -6.0429e-01, 1.0131e+00, -2e+00, 3.1049e+00, -1.9223e+00, 1.9242e-01, 0.0),
    6: (-89.999, -2.2874e-01, -2.7299e-01, 1.7652e+00, -3.1434e+00, 3.0567e+00, -1.16e+00, 0.0),
    7: (-0.97081, -1.0406e-01, 3.1277e-02, -1.9675e-02, 1.5188e-02, -6.5512e-03, 1.3616e-03, -1.0885e-04),
    8: (-88.963, 1.8939e-01, -2.156e-01, 1.3492e-01, -4.991e-02, 1.0726e-02, -1.2378e-03, 5.8247e-05),
    9: (-2.4697, -3.1905e-01, 1.8909e-01, -1.1037e-01, 4.9041e-02, -1.2545e-02, 1.6511e-03, -8.7582e-05),
    10: (-2.6273, -2.2906e-01, 1.4703e-01, -7.4341e-02, 2.3913e-02, -4.5978e-03, 4.8556e-04, -2.155e-05),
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
