"""US10073240B2/embodiment-4: miniature camera lens, 3 elements, 0.748 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.748 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.869173, 3.76, (1.565, 58)),  # 1
    (2.301914347, 9.325, None),
    (-5.095994046, 2.45, (1.661, 20.4)),
    (-3.325599349, 2.414, None),
    (0.0, -0.088, None),  # 5: stop
    (2.083029734, 2.422, (1.565, 58)),
    (-4.38946914, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.789371, 1.122448e-05, -3.805297e-08, -1.382262e-09, -5.37559e-12),
    2: (-1.17553, 6.031157e-03, -7.461882e-05, 7.024257e-06, 6.108866e-07),
    3: (-0.01328151, 1.078556e-03, 5.548639e-04, -2.442256e-05, 5.350328e-07),
    4: (-2.022809, 2.279475e-03, -1.407536e-04, 3.040304e-05, -1.222577e-06),
    6: (-3.528113, 5.611045e-02, 2.053601e-02, -1.000708e-01, 1.12025e-01),
    7: (3.701266, 9.235173e-02, 5.353699e-02, -1.242256e-02, 9.206557e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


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
