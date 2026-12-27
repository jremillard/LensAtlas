"""US10739564B2/table-2: miniature camera lens, 5 elements, 3.367 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.367 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.228, 0.573, (1.5441, 56.12)),  # 1: stop
    (4.609, 0.078, None),
    (157.569, 0.201, (1.6614, 20.41)),
    (6.255, 0.377, None),
    (-6.05, 0.258, (2.024, 20.41)),  # 5
    (-8.049, 0.32, None),
    (-5.977, 0.581, (1.5441, 56.12)),
    (-0.962, 0.313, None),
    (-2.624, 0.295, (1.5352, 56.12)),
    (1.522, 0.329, None),  # 10
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.469, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.022715, -1.4757e-02, 1.1203e-01, -4.4188e-01, 1.0203e+00, -1.4794e+00, 1.2352e+00, -5.0464e-01),
    2: (-57.623, 8.79e-03, -3.381e-01, 1.4926e+00, -3.9812e+00, 6.2918e+00, -5.3641e+00, 1.8304e+00),
    3: (-7.8407, -4.7472e-02, 1.8389e-01, 3.8677e-02, -2.2352e-01, 2.0831e-01, 5.8972e-02, -1.1034e-01),
    4: (38.51, -4.9444e-02, 1.319e+00, -7.6279e+00, 2.9276e+01, -6.4191e+01, 7.5351e+01, -3.6835e+01),
    5: (57.425, -2.3239e-01, 5.6298e-01, -4.0021e+00, 1.6503e+01, -3.8501e+01, 4.7671e+01, -2.4281e+01),
    6: (-3.7517, -1.7318e-01, -3.7778e-02, 3.786e-01, -1.1212e+00, 1.5877e+00, -9.7466e-01, 1.7741e-01),
    7: (-7.6776, -7.6583e-02, 1.1822e-01, -1.845e-01, 1.8399e-01, -9.1175e-02, 2.1364e-02, -1.8989e-03),
    8: (-1.0029, 2.5149e-01, -2.526e-01, 2.4027e-01, -1.3001e-01, 4.087e-02, -7.1651e-03, 5.4142e-04),
    9: (-14.985, -9.2344e-02, 3.8552e-02, -6.5874e-03, 1.0395e-03, -2.207e-04, 3.1058e-05, -1.7088e-06),
    10: (-13.453, -8.7717e-02, 4.3906e-02, -1.9056e-02, 5.2653e-03, -9.0575e-04, 8.7475e-05, -3.4368e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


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
