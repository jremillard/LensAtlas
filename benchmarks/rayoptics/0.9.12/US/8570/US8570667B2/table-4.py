"""US8570667B2/table-4: miniature camera lens, 3 elements, 4.24 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.24 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.276, None),  # 1: stop
    (-8.546, 1.066, (1.53, 55.8)),
    (-1.40531, 0.948, None),
    (-0.50652, 0.359, (1.634, 23.8)),
    (-1.0204, 0.101, None),  # 5
    (1.75425, 1.154, (1.53, 55.8)),
    (-15.2875, 1.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -7.66142e-02, -1.00968e-01, 1.79669e-01, -3.18507e-01, -1.20045e-01, 3.54767e-01, 0.0),
    3: (-0.378698, -2.38672e-02, -3.16739e-02, 1.66252e-02, 1.71306e-02, -2.77641e-02, -1.26604e-03, 7.37143e-03),
    4: (-1.78938, -2.81569e-02, 4.83917e-02, 1.06675e-02, -7.68467e-03, 6.21862e-04, 7.49865e-05, 0.0),
    5: (-2.78425, -1.30532e-02, 1.945e-02, -3.26108e-03, 1.7284e-04, 3.33097e-04, -5.73773e-05, 0.0),
    6: (-11.6625, 1.56492e-02, -1.436e-03, -5.91796e-04, 2.95659e-05, 1.13128e-05, -9.69373e-07, 0.0),
    7: (-1.0, 4.12032e-02, -4.16126e-03, -2.40254e-04, -1.01094e-04, 3.94304e-05, -3.02487e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
