"""US8982479B2/embodiment-1: wide-angle lens, 4 elements, 1.42 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.42 / 2.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.215, 1.0, (1.729, 54.5)),  # 1
    (2.5, 2.19, None),
    (-4.58, 1.159, (1.64, 23.3)),
    (-2.533, 0.664, None),
    (0.0, 0.421, None),  # 5: stop
    (10.165, 1.265, (1.544, 55.9)),
    (-0.661, 0.17, None),
    (-0.409, 0.35, (1.64, 23.3)),
    (-0.708, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.3, None),
    (0.0, 0.8, (1.517, 64.2)),
    (0.0, 1.005, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (3.5691, 1.7495e-02, -4.0283e-03, 4.8859e-04, 1.7863e-05),
    4: (-8.809, -1.798e-02, 1.2812e-03, 2.0468e-04, -7.2716e-05),
    6: (-1.0, -3.438e-02, -5.8189e-02, 8.7163e-02, -1.6733e-01),
    7: (-1.4171, 2.3023e-01, -7.4793e-01, 6.4012e-01, -2.2439e-01),
    8: (-1.901, -2.4873e-01, 1.27e-01, -2.7495e-02, 4.0972e-02),
    9: (-2.9655, -2.0204e-01, 2.3778e-01, -1.1258e-01, 2.7122e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
