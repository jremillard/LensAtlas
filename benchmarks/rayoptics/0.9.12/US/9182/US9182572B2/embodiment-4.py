"""US9182572B2/embodiment-4: miniature camera lens, 5 elements, 2.93 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.93 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.118, None),  # 1: stop
    (1.307, 0.368, (1.544, 55.9)),
    (5.641, 0.278, None),
    (-1.393, 0.23, (1.64, 23.3)),
    (-4.054, 0.035, None),  # 5
    (1.625, 0.32, (1.544, 55.9)),
    (-97.212, 0.455, None),
    (-0.606, 0.26, (1.64, 23.3)),
    (-0.887, 0.03, None),
    (1.015, 0.727, (1.535, 55.7)),  # 10
    (1.096, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0548, -1.2048e-04, 3.4305e-01, -2.7379e+00, 7.195e+00, -1.0464e+01, 2.2802e+00, 0.0),
    3: (-45.398, -6.1521e-02, -1.5413e+00, 8.2684e+00, -3.4355e+01, 6.5511e+01, -4.6917e+01, 0.0),
    4: (-2.0188, -7.4568e-02, -1.3923e+00, 6.8141e+00, -2.2845e+01, 5.3134e+01, -5.1153e+01, 1.0965e+01),
    5: (12.123, -3.3466e-01, -3.9747e-01, 5.7799e+00, -1.7272e+01, 3.0515e+01, -2.5151e+01, 6.7674e+00),
    6: (-9.8882, -1.0455e-01, -9.6212e-02, 6.2728e-01, -1.3278e+00, 1.0454e+00, -2.0091e-01, -9.1191e-02),
    7: (-1.0, 3.3303e-01, -9.1616e-01, 1.3031e+00, -1.1128e+00, 4.0716e-01, 4.4303e-02, -4.7764e-02),
    8: (-4.4849, 6.9037e-02, -6.7405e-01, 1.6329e+00, -1.6524e+00, 8.6025e-01, -2.2823e-01, 2.4392e-02),
    9: (-4.1675, 4.232e-02, -4.2671e-01, 9.4981e-01, -8.1286e-01, 3.4346e-01, -7.2336e-02, 6.0758e-03),
    10: (-7.1309, -1.4197e-01, 7.5822e-02, -3.2034e-02, 1.0793e-02, -2.2843e-03, 2.5755e-04, -1.1788e-05),
    11: (-5.98, -5.05e-02, 1.8944e-03, 5.2119e-03, -2.7022e-03, 6.0632e-04, -6.4652e-05, 2.6871e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
