"""US11320632B2/embodiment-1: miniature camera lens, 7 elements, 4.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.8301, 0.772, (1.544, 56.1)),  # 1: stop
    (6.2991, 0.1447, None),
    (8.2729, 0.2, (1.661, 20.4)),
    (3.5691, 0.1696, None),
    (3.7311, 0.3337, (1.544, 56.1)),  # 5
    (3.762, 0.047, None),
    (2.6622, 0.23, (1.544, 56.1)),
    (5.15, 0.4686, None),
    (-1000.0, 0.3109, (1.661, 20.4)),
    (-1000.0, 0.197, None),  # 10
    (1000.0, 0.5668, (1.639, 23.5)),
    (-1000.0, 0.1428, None),
    (1.688, 0.5353, (1.534, 55.7)),
    (1.173, 0.2666, None),
    (0.0, 0.11, (1.518, 64.2)),  # 15
    (0.0, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.655, 1.2e-02, 9.7e-02, -3.16e-01, 6.1e-01, -7.41e-01, 5.64e-01, -2.62e-01, 6.8e-02, -7e-03),
    2: (-24.0, -1.3e-02, -3.6e-02, 4.1e-02, -4.3e-02, 4.3e-02, -3.6e-02, 2.1e-02, -7e-03, 1e-03),
    3: (-50.687, -3.9e-02, -3.1e-02, 0.0, 2.2e-01, -4.42e-01, 4.48e-01, -2.55e-01, 7.9e-02, -1e-02),
    4: (4.824, -4.3e-02, -6.3e-02, 1.51e-01, -3.83e-01, 8.18e-01, -1.051e+00, 7.67e-01, -2.88e-01, 4.2e-02),
    5: (-12.799, -8e-03, 1.62e-01, -9.39e-01, 2.417e+00, -3.962e+00, 4.125e+00, -2.59e+00, 9e-01, -1.34e-01),
    6: (-42.892, -1.08e-01, 3.17e-01, -8.51e-01, 1.291e+00, -1.549e+00, 1.597e+00, -1.138e+00, 4.54e-01, -7.5e-02),
    7: (-0.353, -2.37e-01, 5.81e-01, -1.663e+00, 3.444e+00, -5.297e+00, 5.688e+00, -3.834e+00, 1.427e+00, -2.23e-01),
    8: (-4.25, -2.5e-02, -4.2e-02, 3.11e-01, -1.013e+00, 1.759e+00, -1.809e+00, 1.126e+00, -3.97e-01, 6.1e-02),
    9: (0.0, 8.3e-02, -8.11e-01, 2.302e+00, -4.184e+00, 5.047e+00, -4.049e+00, 2.072e+00, -6.1e-01, 7.8e-02),
    10: (0.0, 2.63e-01, -1.139e+00, 2.072e+00, -2.444e+00, 1.918e+00, -9.91e-01, 3.23e-01, -6e-02, 5e-03),
    11: (0.0, 4.63e-01, -1.112e+00, 1.591e+00, -1.606e+00, 1.086e+00, -4.77e-01, 1.3e-01, -2e-02, 1e-03),
    12: (0.0, 1.46e-01, -1.7e-01, 1.12e-01, -6.3e-02, 2.9e-02, -9e-03, 2e-03, 0.0, 0.0),
    13: (-10.824, -2.01e-01, 5.3e-02, 1e-02, -9e-03, 2e-03, 0.0, 0.0, 0.0, 0.0),
    14: (-5.597, -1.36e-01, 6.3e-02, -2.5e-02, 8e-03, -1e-03, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
