"""US11360290B2/embodiment-5: telephoto lens, 3 elements, 3.49 mm, f/2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.49 / 2.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (1.052, 1.1, (1.641, 19.4)),
    (-45.249, 0.03, None),
    (1.052, 0.255, (1.641, 19.4)),
    (0.398, 0.949, None),  # 5
    (-2.826, 0.666, (1.641, 19.4)),
    (-0.909, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5171, 4.0589e-02, 3.104e-02, 0.0, 0.0),
    3: (-99.0, 1.7467e-01, -5.968e-01, -2.4896e+00, 7.0244e+00),
    4: (2.6576, -1.1084e+00, -8.1632e-01, -9.8414e+00, 1.4417e+01),
    5: (-0.25492, -1.6941e+00, -1.2505e+00, -2.1087e+01, 0.0),
    6: (7.8147, -1.5488e-01, -3.3582e-01, -8.5337e-02, 0.0),
    7: (-0.5256, -8.4249e-02, -1.3833e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
