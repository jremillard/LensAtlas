"""US9651759B2/embodiment-4: miniature camera lens, 6 elements, 3.21 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.21 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.06, None),  # 1: stop
    (-245.761, 0.2, (1.535, 55.7)),
    (38.629, 0.2, None),
    (1.952, 0.661, (1.535, 55.7)),
    (-3.103, 0.1, None),  # 5
    (36.569, 0.232, (1.64, 23.3)),
    (2.297, 0.548, None),
    (-6.683, 0.494, (1.544, 55.9)),
    (-1.981, 0.152, None),
    (-0.877, 0.235, (1.661, 20.4)),  # 10
    (-1.061, 0.1, None),
    (1.339, 0.831, (1.544, 55.9)),
    (0.929, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-90.0, -1.8844e-01, -8.7305e-02, 6.5247e-02, -3.233e-03, -9.1908e-02, 9.7886e-02, 0.0),
    3: (-90.0, -2.9105e-01, -8.0384e-02, 2.1605e-01, -1.1871e-01, 0.0, 0.0, 0.0),
    4: (-1.3117, -5.7011e-02, -7.6116e-02, 9.5191e-02, -3.5613e-02, 0.0, 0.0, 0.0),
    5: (-71.624, -7.7448e-02, 1.1455e-01, -9.7981e-02, -2.9077e-02, 6.2207e-02, -2.1144e-02, 0.0),
    6: (-90.0, -1.2956e-01, 1.926e-01, 1.239e-02, -1.2677e-01, 5.923e-02, -7.2536e-03, 0.0),
    7: (-26.643, -1.6066e-02, 9.5234e-04, 1.5244e-01, -1.9e-01, 1.0365e-01, -2.4726e-02, 0.0),
    8: (-3.4518, -6.8239e-02, 2.6766e-03, -4.9058e-02, -2.0331e-02, 7.3729e-03, 7.0103e-02, -3.4023e-02),
    9: (0.93187, -8.0651e-02, -1.6651e-02, 1.6941e-02, 2.9677e-02, -5.77e-03, -1.5956e-03, 0.0),
    10: (-4.6853, -1.6795e-01, -2.6194e-02, 1.5064e-01, -4.7476e-02, -1.2787e-02, 2.5068e-03, 8.9057e-04),
    11: (-0.54168, 1.6335e-01, -2.562e-02, 4.056e-03, 8.964e-03, -9.4317e-04, -1.7585e-03, 7.8659e-04),
    12: (-13.906, -8.5698e-02, 4.9418e-02, -4.0377e-02, 2.1111e-02, -5.9175e-03, 8.5586e-04, -5.0907e-05),
    13: (-4.8937, -4.5092e-02, 2.0528e-02, -8.6045e-03, 2.2616e-03, -3.6352e-04, 3.2835e-05, -1.2702e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
