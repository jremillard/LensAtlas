"""US8879173B2/example-1: miniature camera lens, 4 elements, 3.86 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.86 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.864, 0.35, (1.6142, 26)),  # 1
    (3.942, 0.05, None),
    (0.0, 0.08, None),  # 3: stop
    (1.167, 0.517, (1.5247, 56.2)),
    (67.224, 1.0, None),  # 5
    (-0.586, 0.35, (1.6142, 26)),
    (-1.384, 0.05, None),
    (0.969, 0.94, (1.5247, 56.2)),
    (2.599, 0.3, None),
    (0.0, 0.3, (1.5163, 64.1)),  # 10
    (0.0, 1.159, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1825.0, -9.516e-02, -2.527e-02, 8.363e-02, -3.496e-02, 0.0, 0.0, 0.0),
    2: (-2.9, -3.724e-01, 4.51e-01, -3.888e-01, 2.004e-01, 0.0, 0.0, 0.0),
    4: (-6.839, 2.518e-01, -3.07e-01, 4.098e-01, -1.907e-01, 0.0, 0.0, 0.0),
    5: (-45.43, 4.704e-02, -4.397e-02, -9.463e-02, 1.185e-01, 0.0, 0.0, 0.0),
    6: (-3.217, -3.41e-01, 5.147e-02, 7.612e-02, -1.547e-01, 3.503e-02, 1.026e-01, -2.71e-01),
    7: (-0.2938, 2.002e-05, 4.525e-02, 4.123e-02, -1.059e-02, 0.0, 0.0, 0.0),
    8: (-7.58, -2.171e-02, -2.674e-03, 3.063e-03, -4.321e-04, -4.584e-05, 7.107e-06, 1.472e-07),
    9: (-7.795, -3.459e-02, 5.139e-03, -2.142e-03, 4.452e-04, -1.347e-06, -6.215e-06, -1.097e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
