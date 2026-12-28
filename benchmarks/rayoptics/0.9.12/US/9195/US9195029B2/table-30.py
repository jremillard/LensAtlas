"""US9195029B2/table-30: miniature camera lens, 6 elements, 5.183 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.183 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.03, None),  # 1: stop
    (2.8129, 0.582, (1.547, 56.1)),
    (-100.0, 0.112, None),
    (9.0359, 0.526, (1.547, 56.1)),
    (-3.8048, 0.1, None),  # 5
    (-4.5721, 0.736, (1.62, 25.6)),
    (6.8279, 0.518, None),
    (-1.9263, 0.777, (1.547, 56.1)),
    (-1.5686, 0.119, None),
    (-1.9306, 0.52, (1.547, 56.1)),  # 10
    (-2.7908, 0.395, None),
    (2.1374, 0.8, (1.547, 56.1)),
    (1.4874, 0.556, None),
    (0.0, 0.3, (1.519, 64.2)),
    (0.0, 0.547, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.5e-02, -2e-03, -3.9e-02, 3.6e-02, -2.5e-02, 7e-03),
    3: (0.0, -3.3e-02, -1.2e-02, -2.6e-02, 2.5e-02, -8e-03, 1e-03),
    4: (0.0, -1.6e-02, 1e-03, -2.5e-02, 2.6e-02, -3e-03, -1e-03),
    5: (-1.024, -2.3e-02, 1e-03, -1.5e-02, 1.9e-02, -6e-03, 1e-03),
    6: (0.0, 1.8e-02, -2.1e-02, 9e-03, 6e-03, -3e-03, 0.0),
    7: (0.0, 4.9e-02, -1.2e-02, 8e-03, -3e-03, 2e-03, 0.0),
    8: (-4.751, -1.02e-01, 5.6e-02, -1.8e-02, 1e-02, -2e-03, 0.0),
    9: (-0.64, -1.8e-02, 4.3e-02, -1.7e-02, 6e-03, -1e-03, 0.0),
    10: (0.0, 3e-02, -8e-03, -2e-03, 0.0, 0.0, 0.0),
    11: (0.0, -1.9e-02, -1e-03, -1e-03, 0.0, 0.0, 0.0),
    12: (-3.986, -8.8e-02, 2.8e-02, -6e-03, 1e-03, 0.0, 0.0),
    13: (-3.408, -5e-02, 1.5e-02, -3e-03, 0.0, 0.0, 0.0),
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
# From surface 13, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[12:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
