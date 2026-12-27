"""US10156700B2/embodiment-6: miniature camera lens, 6 elements, 4.563 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.563 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.0, None),  # 1
    (0.0, -0.085, None),  # 2: stop
    (2.579290664, 0.606, (1.565, 58)),
    (7.734889904, 0.556, None),
    (5.556318651, 0.253, (1.65, 21.4)),  # 5
    (2.888331595, 0.269, None),
    (7.728664802, 0.537, (1.565, 58)),
    (-22.86501904, 0.68, None),
    (-4.66250381, 0.743, (1.565, 58)),
    (-1.962479007, 0.05, None),  # 10
    (2.41460167, 0.464, (1.583, 30.2)),
    (1.782475086, 0.799, None),
    (2.078176161, 0.397, (1.565, 54.5)),
    (1.366326724, 0.4, None),
    (0.0, 0.2, (1.517, 64.13)),  # 15
    (0.0, 0.445, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.196533, 4.026434e-03, 2.336774e-03, -4.089523e-04, 2.399946e-04, 0.0, 0.0),
    4: (-50.0, 1.013456e-02, -2.971436e-03, 9.681266e-04, -3.267278e-04, 0.0, 0.0),
    5: (-19.77522, -7.128416e-02, 1.97598e-02, -6.821332e-03, 7.49214e-04, 0.0, 0.0),
    6: (1.561681, -9.428671e-02, 2.900219e-02, -8.979447e-03, 1.029104e-03, 0.0, 0.0),
    7: (-0.6455515, -2.599203e-02, 1.157674e-03, -3.039551e-04, -6.128456e-04, 0.0, 0.0),
    8: (-10.08752, -2.490729e-02, -2.651769e-05, 3.595911e-04, -4.705564e-04, 0.0, 0.0),
    9: (-12.65114, -2.97957e-02, 1.626347e-03, 5.929791e-04, -1.404506e-05, 0.0, 0.0),
    10: (-1.071704, -5.029708e-03, -1.656088e-04, -3.525839e-04, 1.886284e-04, 0.0, 0.0),
    11: (-1.802359, -3.219111e-02, 1.885319e-03, 1.425334e-04, -1.613797e-04, 3.597321e-05, -3.203031e-06),
    12: (-2.574175, -2.248485e-02, 6.073019e-04, -3.453233e-05, -6.029119e-06, 5.934568e-07, -1.151533e-07),
    13: (-11.60409, -4.553388e-02, 3.49582e-03, -3.180846e-05, -2.611113e-05, 4.841602e-06, -2.688688e-07),
    14: (-5.450052, -2.712084e-02, 1.106529e-03, 4.771164e-05, -1.019275e-06, -1.085111e-07, -9.4293e-09),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
