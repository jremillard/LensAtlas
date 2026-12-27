"""US8780459B2/embodiment-9: miniature camera lens, 5 elements, 2.9 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.9 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.713, 0.23, (1.53, 55.8)),  # 1
    (2.952, 0.038, None),
    (0.0, 0.019, None),  # 3: stop
    (2.462, 0.459, (1.543, 56.5)),
    (-3.268, 0.478, None),  # 5
    (-0.867, 0.243, (1.633, 23.4)),
    (-1.23, 0.185, None),
    (-1.405, 0.514, (1.535, 56.3)),
    (-0.911, 0.05, None),
    (1.254, 0.477, (1.535, 56.3)),  # 10
    (0.753, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.465, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-39.099, 5.332e-02, -5.8767e-01, 6.7203e-01, -4.1654e-01, 7.6373e-02, -5.9675e-02),
    2: (-1.0, -3.6204e-01, -2.6635e-01, 5.2311e-01, -1.9004e-02, -2.5156e-01, 1.1858e-01),
    4: (-1.0, -2.1943e-01, -2.6629e-01, 2.4003e-01, -9.5375e-01, 9.0016e-01, -3.3912e-01),
    5: (-1.0, -1.5939e-01, -3.1484e-01, 1.9911e-01, -7.3185e-01, 3.8147e-01, -1.384e-01),
    6: (-1.8147, -2.4323e-01, -9.2421e-02, 3.5539e-02, 6.6586e-01, -3.5855e-01, 0.0),
    7: (-3.4448, 5.9776e-02, -1.1676e-01, 1.4246e-01, -2.7984e-02, -7.4004e-03, 0.0),
    8: (-9.284, 7.3505e-02, -1.6206e-02, -2.305e-01, 2.6607e-01, -1.2933e-01, 7.0959e-03),
    9: (-2.5735, -1.1832e-01, 1.8923e-01, -1.7673e-01, 7.3415e-02, 8.8533e-03, -7.491e-03),
    10: (-6.9507, -9.4251e-02, 6.2417e-03, 7.709e-03, -1.2332e-03, -1.7613e-04, 3.3811e-05),
    11: (-3.7669, -1.0213e-01, 3.9678e-02, -1.2235e-02, 2.1624e-03, -1.6883e-04, 1.8718e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
