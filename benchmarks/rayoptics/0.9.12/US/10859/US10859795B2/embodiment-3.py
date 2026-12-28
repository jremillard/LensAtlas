"""US10859795B2/embodiment-3: wide-angle lens, 6 elements, 1.333 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.333 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.15, 0.548, (1.729, 54.68)),  # 1
    (2.994, 1.944, None),
    (-6.087, 1.04, (1.531, 55.839)),
    (1.768, 0.805, None),
    (4.128, 1.467, (1.714, 29.666)),  # 5
    (-4.128, 0.789, None),
    (0.0, 0.088, None),  # 7: stop
    (-18.799, 0.843, (1.531, 55.839)),
    (-1.79, 0.112, None),
    (-1.592, 0.492, (1.661, 20.373)),  # 10
    (8.153, 0.11, None),
    (2.182, 1.767, (1.531, 55.839)),
    (-2.098, 0.4, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1, None),  # 15
    (0.0, 0.4, (1.517, 64.17)),
    (0.0, 2.388, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -1.9139e-04, 2.2645e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-0.8972752, 5.787148e-03, 1.585869e-03, 0.0, 0.0, 0.0, 0.0),
    8: (105.4957, -4.490435e-02, -1.2592272e-02, 1.5978017e-02, -3.844068e-02, 0.0, 0.0),
    9: (0.1289416, -3.133156e-02, -1.4734e-03, -1.787063e-02, 4.129583e-03, 0.0, 0.0),
    10: (-1.510921, 4.1795136e-02, -6.9707006e-02, 3.004172e-03, 7.601312e-03, 0.0, 0.0),
    11: (-519.4404, -3.40789e-03, 7.928762e-03, -1.180959e-03, -1.86297e-03, 0.0, 0.0),
    12: (-20.16761, -1.12502e-03, -1.007733e-02, 2.5756216e-02, -1.537442e-02, 4.196863e-03, -4.7823e-04),
    13: (0.0, 1.2505667e-02, -2.067933e-03, 6.025604e-03, -3.42719e-03, 1.391414e-03, -1.8973e-04),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
