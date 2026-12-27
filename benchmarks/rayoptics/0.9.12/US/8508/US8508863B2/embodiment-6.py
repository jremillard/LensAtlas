"""US8508863B2/embodiment-6: miniature camera lens, 4 elements, 2.17 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.17 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.04061, 0.422, (1.544, 55.9)),  # 1
    (-4.527, -0.04, None),
    (0.0, 0.4, None),  # 3: stop
    (-4.1256, 0.236, (1.64, 23.3)),
    (4.0503, 0.146, None),  # 5
    (-1.82746, 0.57, (1.544, 55.9)),
    (-0.57462, 0.03, None),
    (0.93634, 0.3, (1.544, 55.9)),
    (0.47495, 0.6, None),
    (0.0, 0.21, (1.516, 64.1)),  # 10
    (0.0, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.45472, -9.96231e-02, -3.79695e-01, 3.93559e-01, -1.68411e+00, 0.0, 0.0, 0.0),
    2: (-78.9932, -4.43364e-01, 1.12442e-01, -1.0935e+00, 1.63327e+00, 0.0, 0.0, 0.0),
    4: (-15.7621, -8.75475e-01, 2.40491e-01, 4.00668e-01, -1.53224e-01, 3.47448e+00, 0.0, 0.0),
    5: (-90.0, -3.03125e-01, -1.24266e-01, 2.79367e-01, 0.0, 0.0, 0.0, 0.0),
    6: (4.02138, 7.34575e-01, -3.82659e+00, 1.87624e+01, -6.3827e+01, 1.3403e+02, -1.48739e+02, 6.77632e+01),
    7: (-4.16412, -8.34436e-01, 1.7328e+00, -2.1501e+00, -4.48594e-01, 4.6409e+00, -2.78609e+00, -3.05097e-01),
    8: (-6.55019, -1.67469e-01, 1.33907e-01, -1.30106e-01, 1.3667e-01, -8.41445e-02, 2.50037e-02, -2.74831e-03),
    9: (-4.11699, -2.10292e-01, 1.85877e-01, -1.47742e-01, 7.61544e-02, -1.91329e-02, 3.93397e-04, 4.82787e-04),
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
