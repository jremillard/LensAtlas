"""US10816779B2/embodiment-7: miniature camera lens, 4 elements, 0.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-424.9978, 0.2, (1.62, 60.5)),  # 1
    (0.445, 0.5345, None),
    (0.6862, 0.5882, (1.73, 29)),
    (5.2123, 0.3121, None),
    (0.0, 0.0501, None),  # 5: stop
    (-231.0644, 0.2667, (1.5, 69.2)),
    (-1.8361, 0.0545, None),
    (-65.3611, 0.5996, (1.62, 60.5)),
    (-0.8345, 0.1797, None),
    (0.0, 0.21, (1.52, 64.2)),  # 10
    (0.0, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.0, 2.3974e-02, -4.3517e-03, 5.9793e-04, 1.7367e-06),
    2: (-0.8803, -7.8139e-01, 3.7971e-01, -3.4547e-01, 9.5767e-02),
    3: (-0.883, -2.0681e-01, -4.4696e-01, 3.3855e-01, -8.1318e-02),
    4: (0.00000000000000077802, -1.8355e-01, 3.9193e-01, -5.8039e-01, 2.7825e-01),
    7: (-1.7037, -1.8402e+00, 2.1193e+01, -5.4949e+01, 2.8616e+01),
    8: (0.0000000000022171, -2.1734e+00, 1.2391e+01, -2.604e+01, 1.8816e+01),
    9: (0.1117, 9.9263e-02, -8.6777e-02, -3.0331e-01, 1.7638e+00),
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
