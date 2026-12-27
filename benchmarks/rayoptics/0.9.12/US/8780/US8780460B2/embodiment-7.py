"""US8780460B2/embodiment-7: miniature camera lens, 5 elements, 1.9 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.9 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.051, None),  # 1: stop
    (1.136, 0.275, (1.535, 55.7)),
    (2.353, 0.09, None),
    (1.192, 0.173, (1.634, 23.8)),
    (1.151, 0.146, None),  # 5
    (-6.452, 0.506, (1.535, 55.7)),
    (-0.519, 0.07, None),
    (-0.407, 0.26, (1.634, 23.8)),
    (-0.63, 0.035, None),
    (0.945, 0.34, (1.535, 55.7)),  # 10
    (0.514, 0.4, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.072538, -7.043e-02, 6.2522e-01, -5.6964e+00, 1.653e+01, -3.9358e+01, -3.3652e+00, 0.0),
    3: (-29.115, -8.2254e-01, 7.0715e-01, -4.1985e+00, -9.8326e+00, -5.9881e+00, -1.0997e+01, 0.0),
    4: (-4.0355, -1.4653e+00, -1.5953e+00, -2.5232e+00, 1.073e+01, -8.8228e+01, -1.7784e+01, 0.0),
    5: (-2.734, -7.1558e-01, -2.5158e+00, 5.2723e+00, 7.7263e+00, -6.3109e+01, 3.3553e+01, 1.2556e+02),
    6: (-21.78, -2.6246e-01, -1.5957e+00, 4.2907e+00, -7.5131e+00, 1.1683e+01, 5.6101e+01, -9.7455e+01),
    7: (-1.331, 2.4214e-01, -9.4477e-01, 2.0795e+00, -5.9593e+00, 5.8606e+00, 1.1484e+01, 8.0803e+00),
    8: (-2.6656, 3.7238e-01, 1.4517e-01, 3.2541e+00, -1.9746e+01, 3.9544e+01, -3.4195e+01, 4.5428e+00),
    9: (-4.3313, -5.5351e-02, 1.8656e+00, -5.0195e+00, 8.7785e+00, -8.7128e+00, 3.442e+00, -3.6948e-02),
    10: (-3.4998, -1.5893e+00, 4.0076e+00, -7.9985e+00, 1.0974e+01, -8.9124e+00, 3.8645e+00, -6.9725e-01),
    11: (-4.0896, -6.3671e-01, 1.2313e+00, -1.9497e+00, 2.0349e+00, -1.3194e+00, 4.7646e-01, -7.2472e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
