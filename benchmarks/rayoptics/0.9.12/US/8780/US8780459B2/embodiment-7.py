"""US8780459B2/embodiment-7: miniature camera lens, 5 elements, 2.74 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.74 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.012, None),  # 1: stop
    (3.044, 0.629, (1.535, 56.3)),
    (-3.805, 0.102, None),
    (-17.682, 0.268, (1.634, 23.8)),
    (-4.049, 0.274, None),  # 5
    (-0.925, 0.24, (1.634, 23.8)),
    (-4.578, 0.075, None),
    (-65.199, 0.631, (1.544, 55.9)),
    (-1.551, 0.179, None),
    (1.061, 0.633, (1.544, 55.9)),  # 10
    (0.938, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-46.033, 1.136e-01, -5.3259e-01, 6.1154e-01, -8.9683e-01, 3.3212e-02, -7.8813e-02),
    3: (-1.0, -4.4679e-01, -9.7161e-02, 2.2254e-01, -7.1436e-02, -2.94e-01, 1.4811e-01),
    4: (-14.833, -2.8922e-01, -5.1584e-01, 8.6943e-01, -8.1948e-01, 7.5114e-01, -3.2533e-01),
    5: (-1.0, 8.8274e-02, -4.9045e-01, 5.2088e-01, -4.1047e-01, 3.2347e-01, -2.1229e-01),
    6: (-4.27803, -8.12057e-02, -2.86822e-02, -7.73068e-02, 4.54747e-01, -3.38013e-01, 0.0),
    7: (-50.0, 6.9569e-02, -1.4718e-01, 1.1647e-01, -3.6458e-02, 1.0391e-03, 0.0),
    8: (891.58, -2.0845e-02, 9.7413e-02, -2.4135e-01, 2.6211e-01, -1.4e-01, 2.9203e-02),
    9: (-0.91704, -1.22e-01, 2.0598e-01, -1.6665e-01, 6.8245e-02, 4.8586e-03, -5.5745e-03),
    10: (-3.4146, -4.203e-02, -1.8744e-02, 7.9622e-03, -4.217e-04, -1.4169e-04, 1.5094e-05),
    11: (-1.638, -1.4795e-01, 5.6785e-02, -1.5201e-02, 2.4266e-03, -2.0163e-04, 6.4568e-06),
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
