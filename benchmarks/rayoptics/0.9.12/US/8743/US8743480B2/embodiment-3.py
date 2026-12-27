"""US8743480B2/embodiment-3: wide-angle lens, 5 elements, 1.74 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.74 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.339, 0.536, (1.544, 55.9)),  # 1
    (-1.784, 0.312, None),
    (-2.552, 0.459, (1.544, 55.9)),
    (-2.247, -0.045, None),
    (0.0, 0.145, None),  # 5: stop
    (41.021, 0.96, (1.544, 55.9)),
    (-0.811, 0.322, None),
    (-0.365, 0.257, (1.65, 21.4)),
    (-0.927, 0.108, None),
    (0.609, 0.523, (1.544, 55.9)),  # 10
    (1.353, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-17.867, 4.042e-02, -7.4473e-03, -1.838e-04, 1.4708e-03, -5.0119e-04, 6.143e-05, 0.0),
    2: (-14.319, 8.9781e-02, -8.3315e-02, 7.6879e-02, -4.2216e-02, 1.2715e-02, -1.4999e-03, 0.0),
    3: (-13.226, 1.9807e-01, -1.2968e+00, 3.9702e+00, -6.2798e+00, 3.9352e+00, 6.9211e-10, 0.0),
    4: (-20.0, -1.2426e-01, 1.1205e+00, -8.2112e+00, 1.7385e+01, 3.9568e+00, 1.6595e-09, 0.0),
    6: (-1.0, -9.2555e-02, 6.4755e-01, -1.1413e+01, 3.979e+01, -6.6614e+01, 5.6571e+01, 0.0),
    7: (-7.11122, -1.3189e+00, 3.0021e+00, -5.8405e+00, 6.0265e+00, -3.2228e+00, 8.4172e-01, 0.0),
    8: (-2.7786, -1.5732e+00, 6.4761e+00, -1.3283e+01, 1.5179e+01, -8.4341e+00, 1.5699e+00, 7.7459e-04),
    9: (-0.54558, -3.9675e-01, 2.475e+00, -3.7665e+00, 3.2984e+00, -1.5429e+00, 2.9261e-01, 0.0),
    10: (-5.7957, 3.2715e-02, -1.7802e-01, 1.8732e-01, -1.2695e-01, 4.9531e-02, -9.8246e-03, 4.912e-04),
    11: (-0.73014, -1.1791e-01, -9.5384e-02, 1.4286e-01, -9.6041e-02, 3.4245e-02, -6.3834e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
