"""US9429735B2/embodiment-5: camera lens, 4 elements, 6.25 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.25 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.184, None),  # 1: stop
    (4.51, 1.543, (1.517, 64.2)),
    (-14.727, 1.054, None),
    (172.223, 2.0, (1.639, 23.5)),
    (3.477, 0.368, None),  # 5
    (18.687, 2.0, (1.544, 55.9)),
    (-1.529, 0.07, None),
    (5.055, 0.976, (1.544, 55.9)),
    (1.306, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.1, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.492, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.1409e-02, 6.3593e-04, -4.1892e-04, 2.6839e-04, -1.513e-04, 2.9419e-05),
    5: (-2.8115, -1.4574e-02, -1.2261e-03, 9.0124e-04, -3.4805e-04, 8.7702e-05, -5.8977e-06),
    6: (-1.0, -9.1092e-03, -7.7863e-03, 1.9986e-03, 3.3046e-04, -7.247e-05, 1.5277e-06),
    7: (-3.1206, -2.2785e-02, 3.9095e-03, -7.8062e-04, 1.5454e-04, 2.1912e-05, -3.2868e-06),
    8: (-43.108, -2.1873e-02, -6.6779e-04, 2.3921e-03, -5.4072e-04, 3.4106e-05, 0.0),
    9: (-4.3745, -3.746e-02, 5.3898e-03, -4.5282e-04, -2.2174e-05, 3.6455e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
