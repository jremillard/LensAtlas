"""US9703077B2/embodiment-4: miniature camera lens, 5 elements, 3.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.73224, 1.824528, (1.697638, 53.0772)),  # 1
    (4.4537, 5.719102, None),
    (-71.2983, 3.346018, (1.6425, 22.465)),
    (-8.55674, 4.819388, None),
    (0.0, 0.411043, None),  # 5: stop
    (-2.74745, 0.406332, (1.6425, 22.465)),
    (68.4162, 0.106082, None),
    (2.84484, 1.947973, (1.5441, 56.09)),
    (-4.33717, 0.307257, None),
    (18.93412, 0.57308, (1.546532, 57.5857)),  # 10
    (-101.224, 0.7, None),
    (0.0, 0.7, (1.517, 64.13)),
    (0.0, 6.21241, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (46.693935, 4.06362e-05, 4.1047e-05, -2.69447e-06, 1.08908e-07),
    4: (-5.016332, -4.00507e-04, 2.26486e-05, -2.13401e-06, 7.98074e-08),
    6: (-14.936156, 1.47864e-03, 1.20235e-03, -1.84135e-03, 4.04775e-04),
    7: (42.930859, 1.81044e-02, -4.626e-03, 1.57706e-04, 5.13214e-05),
    8: (-14.690642, 4.33249e-03, -1.48243e-03, 1.03019e-04, -9.62253e-06),
    9: (0.037961, -1.10035e-03, 1.33296e-04, 1.00135e-05, -9.15092e-06),
    10: (10.155042, 4.34032e-04, -1.74887e-04, 3.18148e-05, -1.61547e-06),
    11: (1065.289019, 2.09979e-04, -2.87681e-04, 5.27868e-05, -3.16604e-06),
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
