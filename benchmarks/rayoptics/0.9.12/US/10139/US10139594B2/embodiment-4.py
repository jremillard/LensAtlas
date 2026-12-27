"""US10139594B2/embodiment-4: miniature camera lens, 4 elements, 9.07 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.07 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.054, 0.896, (1.515, 56.5)),  # 1
    (-10.438, -0.175, None),
    (0.0, 0.245, None),  # 3: stop
    (-10.929, 2.7, (1.607, 26.6)),
    (11.177, 1.707, None),  # 5
    (25.39, 0.651, (1.66, 20.4)),
    (-32.258, 0.533, None),
    (-1.903, 0.43, (1.607, 26.6)),
    (-3.265, 0.958, None),
    (0.0, 0.3, (1.51, 64.2)),  # 10
    (0.0, 0.998, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3192, -9.8849e-04, 3.9763e-03, -8.8399e-03, 7.311e-03, -3.592e-03, 8.3063e-04, -7.1313e-05),
    2: (5.3544, -3.4092e-03, -2.9437e-03, 1.1507e-03, -8.3361e-04, 3.1932e-04, -3.9147e-05, 0.0),
    4: (25.481, 4.7673e-03, -1.4014e-04, 5.829e-04, -2.9761e-04, 3.9248e-04, -7.7933e-05, 0.0),
    5: (12.775, 1.3879e-03, 3.3014e-03, -2.5224e-03, 1.3061e-03, -2.1653e-04, 0.0, 0.0),
    6: (-90.0, -4.9379e-02, 1.8272e-03, -7.5672e-03, 2.2661e-03, -7.2849e-04, 1.9312e-04, 0.0),
    7: (90.0, -6.816e-02, 1.7859e-02, -6.0551e-03, 1.1533e-03, -9.1998e-05, 1.2551e-05, 0.0),
    8: (-0.81251, -4.148e-02, 9.5555e-02, -5.1082e-02, 1.5871e-02, -2.9936e-03, 3.1767e-04, -1.448e-05),
    9: (-0.22018, -6.7705e-03, 4.9619e-02, -2.5663e-02, 6.8455e-03, -1.0549e-03, 8.8737e-05, -3.095e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
