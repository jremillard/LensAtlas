"""US9176300B2/embodiment-7: wide-angle lens, 6 elements, 2.05 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.05 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.58, 1.759, (1.535, 55.7)),  # 1
    (1.608, 1.941, None),
    (-4.242, 2.001, (1.544, 55.9)),
    (-2.63, 0.05, None),
    (0.0, 0.309, None),  # 5: stop
    (4.729, 1.387, (1.497, 81.3)),
    (-2.886, 0.812, None),
    (89.9, 0.5, (1.839, 23.9)),
    (2.857, 2.0, (1.497, 81.3)),
    (50.73, 0.34, None),  # 10
    (2.275, 0.4, (1.535, 55.7)),
    (5.28, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),  # 15
    (0.0, 0.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-21.826, -5.5431e-04, 1.25e-04, -5.6679e-06, 1.1749e-07, 0.0, 0.0),
    2: (-1.0712, 1.1645e-02, 2.0705e-03, 1.0359e-03, -2.3032e-04, 0.0, 0.0),
    3: (3.4914, -1.5523e-02, -2.9505e-03, 2.279e-03, -3.7717e-05, 0.0, 0.0),
    4: (-4.125, -1.3489e-02, 6.2242e-03, -1.7722e-03, 8.3496e-04, 0.0, 0.0),
    6: (2.3988, 4.6076e-03, -2.8625e-03, 7.0915e-04, -1.3561e-04, 0.0, 0.0),
    7: (0.78171, -9.5407e-03, 5.5956e-03, -3.8724e-04, 4.5411e-05, 0.0, 0.0),
    8: (-1.0, -2.5e-02, 4.1037e-03, -9.7732e-04, 7.8961e-05, 2.6745e-04, -1.7561e-05),
    10: (-90.0, -5.9188e-02, 1.2111e-02, -1.2659e-03, 6.0861e-05, 0.0, 0.0),
    11: (-8.9183, 1.131e-01, -6.284e-02, 1.4194e-02, -2.1945e-03, 8.867e-05, -1.8619e-06),
    12: (2.6442, 1.3173e-01, -7.2296e-02, 1.5554e-02, -1.7005e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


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
