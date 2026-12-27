"""US8982483B2/embodiment-8: miniature camera lens, 4 elements, 3.65 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.65 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.48101, 0.452, (1.544, 55.9)),  # 1
    (-3.797, 0.004, None),
    (0.0, 0.135, None),  # 3: stop
    (-2.49087, 0.38, (1.607, 26.6)),
    (-9.0413, 1.0, None),  # 5
    (12.8982, 1.194, (1.53, 55.8)),
    (-1.16189, 0.431, None),
    (-0.97484, 0.32, (1.583, 30.2)),
    (-19.6369, 0.4, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.87192, 1.2394e-03, -1.05364e-02, 2.63231e-02, -1.13445e-02, -3.73396e-02),
    2: (-36.2045, 1.13078e-02, 1.6429e-02, -4.92519e-02, -2.83581e-02, -1.12494e-03),
    4: (-1.86367, 2.04438e-01, -9.82662e-02, -2.35686e-01, 2.33035e-01, -1.33896e-02),
    5: (9.9915, 1.37504e-01, -1.14949e-01, 1.39176e-02, -4.22944e-03, 1.6167e-02),
    6: (9.99694, -4.33619e-02, -5.74402e-03, 8.38488e-03, -3.69761e-03, -1.47195e-04),
    7: (-0.823274, 2.99948e-02, -3.34294e-02, 2.45732e-02, -8.54797e-03, 1.37755e-03),
    8: (-0.921792, 3.08283e-02, -1.3217e-02, 6.51375e-03, -6.1473e-04, -2.21461e-04),
    9: (-1.0, -1.2922e-02, -3.72086e-03, -7.0268e-05, 9.96589e-05, -4.26718e-06),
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
