"""US9753254B2/embodiment-6: miniature camera lens, 4 elements, 6.39 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.39 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (1.516, 0.777, (1.544, 55.9)),
    (-88.981, 0.284, None),
    (-3.088, 0.279, (1.639, 23.5)),
    (5.71, 1.393, None),  # 5
    (14.064, 0.673, (1.639, 23.5)),
    (-4.082, 1.014, None),
    (-1.373, 0.435, (1.639, 23.5)),
    (-5.757, 0.329, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1053, 3.5535e-02, 9.8694e-03, -1.2705e-04, 1.699e-03, 1.918e-03, 0.0),
    3: (90.0, 4.3661e-03, 6.7219e-03, -4.1387e-03, 5.7355e-03, -3.4432e-03, 0.0),
    4: (1.9337, 3.2186e-01, -3.5539e-01, 2.7169e-01, -1.4385e-01, 3.0226e-02, 0.0),
    5: (31.639, 3.8264e-01, -2.9068e-01, 1.8593e-01, -6.9527e-02, -2.1201e-02, 3.0767e-02),
    6: (75.196, 7.2609e-02, -4.5937e-02, 2.1846e-02, -1.371e-02, -1.1498e-03, 1.951e-03),
    7: (-8.5008, 1.9171e-02, -1.7054e-02, -1.6971e-02, 4.0479e-03, 5.3699e-04, 1.1367e-04),
    8: (-1.5317, -2.3156e-01, 1.0338e-01, 2.1037e-02, -3.4804e-03, -1.6737e-03, -6.6563e-04),
    9: (7.0704, -1.9246e-01, 1.2669e-01, -2.2055e-02, 2.0002e-03, 3.1389e-03, -1.0014e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
