"""US10782505B2/embodiment-11: camera lens, 6 elements, 10.4 mm, f/2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.4 / 2.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.321, None),  # 1: stop
    (2.716, 1.415, (1.534, 55.9)),
    (14.367, 0.09, None),
    (7.62, 0.461, (1.53, 55.8)),
    (13.086, 0.374, None),  # 5
    (9.711, 0.21, (1.669, 19.5)),
    (3.792, 0.777, None),
    (11.247, 0.21, (1.669, 19.5)),
    (5.59, 2.22, None),
    (53.897, 0.798, (1.656, 21.3)),  # 10
    (-4.475, 0.045, None),
    (-14.615, 0.21, (1.534, 55.9)),
    (3.866, 0.386, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 2.023, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30541, 3.3735e-04, 4.0415e-04, -9.1012e-05, 3.312e-05, -3.9586e-06, 0.0, 0.0),
    3: (-1.355, -4.5316e-03, 2.3189e-03, -6.3084e-04, 6.2404e-05, -1.0855e-06, 0.0, 0.0),
    4: (0.55434, -1.1436e-03, 2.0996e-03, -3.5058e-03, 1.5847e-03, -3.0644e-04, 2.2865e-05, 0.0),
    5: (-40.528, 5.6208e-03, -9.1294e-03, 3.3325e-03, 3.6745e-05, -2.1255e-04, 2.9494e-05, 0.0),
    6: (-61.72, -2.7916e-02, 2.4191e-02, 5.9429e-03, -8.968e-03, 2.5606e-03, -2.3149e-04, 0.0),
    7: (-23.703, 2.0088e-02, 2.672e-03, 2.9096e-02, -1.7707e-02, 3.0088e-03, 6.7013e-05, 0.0),
    8: (2.6611, -4.4231e-02, 4.96e-02, -6.8524e-03, -4.3321e-03, 1.9039e-03, -2.2628e-04, 0.0),
    9: (-23.939, -1.9775e-02, 3.9137e-02, -5.5404e-03, -3.6524e-03, 1.7586e-03, -2.3961e-04, 0.0),
    10: (50.832, -1.7932e-02, 2.9051e-03, -1.5031e-03, 6.8085e-04, -1.7707e-04, 1.813e-05, 0.0),
    11: (-1.6046, -8.7348e-04, -1.454e-02, 7.518e-03, -2.1418e-03, 3.8114e-04, -5.7232e-05, 5.4449e-06),
    12: (-8.0953, -8.3593e-02, 3.1311e-02, -1.2127e-02, 4.611e-03, -1.2607e-03, 1.8134e-04, -9.5809e-06),
    13: (-26.636, -5.566e-02, 2.4128e-02, -7.9634e-03, 1.8023e-03, -2.6351e-04, 2.2458e-05, -8.5264e-07),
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
