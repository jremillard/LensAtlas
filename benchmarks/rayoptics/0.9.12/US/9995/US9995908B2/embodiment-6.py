"""US9995908B2/embodiment-6: miniature camera lens, 4 elements, 3.15 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.15 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.177, None),  # 1: stop
    (1.559, 0.673, (1.534, 55.9)),
    (15.005, 0.339, None),
    (-2.529, 0.329, (1.671, 19.5)),
    (20.0, 0.175, None),  # 5
    (2.313, 0.518, (1.559, 40.4)),
    (-4.761, 0.415, None),
    (1.474, 0.443, (1.559, 40.4)),
    (0.939, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3698, -2.2915e-02, 3.706e-01, -1.5253e+00, 3.001e+00, -3.0526e+00, 1.158e+00, 0.0),
    3: (63.832, -1.6219e-01, 2.5008e-01, -1.2548e+00, 2.2e+00, -1.8168e+00, 5.6804e-01, 0.0),
    4: (-50.878, -8.0212e-01, 1.5751e+00, -3.1828e+00, 5.3355e+00, -4.4749e+00, 1.3985e+00, 0.0),
    5: (-80.914, -5.0455e-01, 3.4463e-01, 6.1083e-01, -1.4919e+00, 1.6268e+00, -6.4645e-01, 0.0),
    6: (-5.8278, -7.362e-02, -2.6326e-01, 5.9626e-01, -5.9049e-01, 3.1539e-01, -8.9663e-02, 1.0773e-02),
    7: (-7.8996, 1.4036e-01, -3.7157e-01, 4.561e-01, -2.933e-01, 1.0522e-01, -2.0295e-02, 1.6401e-03),
    8: (-1.699, -3.605e-01, 1.9057e-02, 1.0739e-01, -5.6199e-02, 1.2928e-02, -1.4541e-03, 6.4275e-05),
    9: (-3.1904, -2.019e-01, 8.4957e-02, -2.2749e-02, 2.7859e-03, 1.3255e-04, -6.3499e-05, 3.9831e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
