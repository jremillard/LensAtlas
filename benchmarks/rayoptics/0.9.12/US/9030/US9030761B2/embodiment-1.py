"""US9030761B2/embodiment-1: miniature camera lens, 3 elements, 2.91 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.91 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.054, None),  # 1: stop
    (1.805, 0.437, (1.607, 26.6)),
    (3.351, 0.614, None),
    (-1.899, 0.641, (1.514, 56.8)),
    (-1.692, 0.205, None),  # 5
    (0.916, 0.42, (1.535, 55.7)),
    (1.014, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.1879, -7.4132e-02, 1.4339e+00, -7.6675e+00, 1.8005e+01, -1.4389e+01),
    3: (-0.0068864, 1.0594e-01, -2.4954e-03, 4.0174e-01, -1.3885e+00, 1.1692e+00),
    4: (-0.56265, 6.525e-03, 4.0087e-01, -8.064e-01, 8.8293e-01, -3.5663e-01),
    5: (0.46592, -2.6429e-01, 5.5619e-01, -5.7479e-01, 3.7058e-01, -8.7804e-02),
    6: (-4.4868, 1.4944e-01, -1.5099e-01, 5.5919e-02, -9.1491e-03, 5.4667e-04),
    7: (-1.6414, -8.1503e-03, -5.1567e-02, 2.1324e-02, -3.2691e-03, 1.714e-04),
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
