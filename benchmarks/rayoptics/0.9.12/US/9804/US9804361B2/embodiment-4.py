"""US9804361B2/embodiment-4: miniature camera lens, 4 elements, 2.298 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.298 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.46690209, 2.5, (1.542, 56.13)),  # 1
    (1.962228446, 2.134, None),
    (-10.36011616, 2.23, (1.55, 50.9)),
    (-3.757562873, 1.67, None),
    (0.0, 0.441, None),  # 5: stop
    (3.05376626, 1.247, (1.544, 56.09)),
    (-1.602403602, 0.339, None),
    (-1.588929712, 0.3, (1.642, 22.46)),
    (-10.89262308, 1.654, None),
    (0.0, 0.7, (1.517, 64.13)),  # 10
    (0.0, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (72.84591, -1.58058e-04, 7.383276e-06, -3.233365e-08, -3.9689e-10),
    2: (-0.2508317, 3.079482e-03, -8.998777e-04, 4.066232e-04, -8.798391e-05),
    3: (-70.66594, -8.903484e-03, 8.296409e-04, -8.071151e-04, 9.759188e-05),
    4: (-5.874358, -6.756163e-03, -1.459917e-03, 3.321152e-04, -4.517039e-06),
    6: (-27.83616, 9.431562e-02, -2.116436e-01, 2.414795e-01, -2.778326e-01),
    7: (0.8368587, -1.185368e-02, -2.013017e-02, 4.666249e-03, 1.389478e-04),
    8: (0.3209014, -2.447575e-02, -3.292846e-02, -1.420981e-02, 2.648137e-02),
    9: (-90.0, 9.881778e-03, -7.995588e-03, 1.10777e-02, -2.938729e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
