"""US8724235B2/embodiment-3: miniature camera lens, 3 elements, 1.7 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.7 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.45559, 0.414, (1.544, 55.9)),  # 1
    (-1.46672, -0.038, None),
    (0.0, 0.352, None),  # 3: stop
    (-0.36549, 0.25, (1.634, 23.8)),
    (-0.46465, 0.058, None),  # 5
    (1.68832, 0.519, (1.544, 55.9)),
    (1.23956, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-41.8865, 9.43122e-01, -9.6501e+00, 3.14117e+01, -7.45039e+01, 0.0),
    2: (0.0, -9.48167e-01, 1.13202e+00, -1.13477e+01, 4.20205e+01, 0.0),
    4: (-2.00315, -1.39775e+00, 1.39985e+01, 1.5048e+01, -1.57359e+02, 0.0),
    5: (-2.13661, -6.05446e-01, 6.49971e+00, 9.11346e+00, -3.77079e+01, 0.0),
    6: (-25.7014, -4.38448e-03, -7.67919e-02, 4.78071e-03, 0.0, 0.0),
    7: (-20.2952, -3.25462e-01, 5.37882e-01, -6.92228e-01, 4.27423e-01, -1.19507e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
