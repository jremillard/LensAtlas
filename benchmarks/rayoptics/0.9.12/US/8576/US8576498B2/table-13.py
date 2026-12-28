"""US8576498B2/table-13: miniature camera lens, 5 elements, 4.41 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.41 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.474619, 0.691, (1.53, 55.8)),  # 1
    (-31.833451, 0.076, None),
    (0.0, -0.006, None),  # 3: stop
    (5.173336, 0.3, (1.633, 23.4)),
    (1.559693, 0.235, None),  # 5
    (-25.532765, 0.638, (1.583, 30.2)),
    (-2.586935, 0.288, None),
    (-7.024586, 0.318, (1.65, 21.4)),
    (-23.959056, 0.349, None),
    (-75.757576, 1.04, (1.535, 56.3)),  # 10
    (3.07001, 0.405, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.538544, -1.81825e-02, 7.92447e-03, -4.47842e-02, 5.74699e-02, -2.70587e-02, 0.0, 0.0),
    2: (20.0, 3.72594e-03, 7.22325e-02, 1.57575e-02, -1.80098e-01, 1.31935e-01, 0.0, 0.0),
    4: (0.499528, -1.23546e-01, 2.22521e-01, -2.56299e-01, 1.01947e-01, -6.30382e-02, 0.0, 0.0),
    5: (0.789119, -1.29272e-01, 1.57905e-01, -5.5767e-03, -1.01245e-01, 2.36824e-01, 0.0, 0.0),
    6: (-20.0, -5.27055e-02, -1.52118e-01, 6.02143e-01, -1.25652e+00, 1.36627e+00, 0.0, 0.0),
    7: (-2.56133, -1.25975e-01, -6.7979e-02, 2.80233e-02, 1.24002e-02, -6.51218e-03, 0.0, 0.0),
    8: (-98.5755, -7.58045e-02, -1.00251e-01, 7.46284e-02, -1.6271e-02, -9.70294e-03, 6.72061e-03, 0.0),
    9: (92.9133, -1.31939e-02, -4.09038e-02, 6.7525e-02, -4.79143e-02, 1.25041e-02, -4.50138e-04, 0.0),
    10: (100.0, -1.72919e-01, 5.16841e-02, 8.13055e-03, -8.47219e-03, -2.28012e-03, 5.26238e-04, 1.59268e-04),
    11: (-6.14059, -9.69126e-02, 2.94801e-02, -8.08567e-03, 8.85424e-04, 4.72844e-05, -2.52045e-05, 1.92721e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
