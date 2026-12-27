"""US9341815B1/embodiment-5: miniature camera lens, 3 elements, 2.21 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.21 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.017, 0.847, (1.57, 30.2)),  # 1
    (-2.602, -0.005, None),
    (0.0, 0.462, None),  # 3: stop
    (-0.71, 0.303, (1.57, 30.2)),
    (-0.508, 0.035, None),  # 5
    (2.147, 0.3, (1.57, 30.2)),
    (0.664, 0.5, None),
    (0.0, 0.21, (1.511, 64.2)),
    (0.0, 0.395, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1133, -1.1629e-01, -1.1942e-01, 9.0142e-02, -1.9929e-01, 0.0, 0.0, 0.0),
    2: (-39.407, -4.8972e-01, 6.2739e-02, 5.0065e+00, -1.437e+01, 0.0, 0.0, 0.0),
    4: (-2.6662, -6.2132e-01, -6.7032e-01, -2.884e+01, 4.0937e+02, -1.3893e+03, 1.503e+03, 0.0),
    5: (-7.6139, -5.8237e+00, 4.7157e+01, -2.6195e+02, 8.7454e+02, -1.4452e+03, 9.1666e+02, 0.0),
    6: (-21.61, -3.0871e+00, 1.9178e+01, -8.8574e+01, 2.6288e+02, -4.6607e+02, 4.425e+02, -1.7194e+02),
    7: (-8.6592, -1.02e+00, 2.908e+00, -6.7775e+00, 9.8232e+00, -8.1434e+00, 3.1542e+00, -3.4105e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
