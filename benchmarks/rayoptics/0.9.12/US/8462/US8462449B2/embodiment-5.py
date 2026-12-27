"""US8462449B2/embodiment-5: miniature camera lens, 3 elements, 4.37 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.37 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.92105, 0.695, (1.514, 56.8)),
    (-20.79, 0.731, None),
    (-0.53953, 0.297, (1.634, 23.8)),
    (-0.86471, 0.068, None),  # 5
    (2.82964, 1.78, (1.53, 55.8)),
    (-9.9399, 0.9, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.874, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-10.9327, 1.52203e-01, -1.94465e-01, 1.13389e-01, -1.08349e-01, 1.35801e-03),
    3: (181.219, -8.77749e-02, -2.14316e-01, 2.16338e-01, -1.33652e-01, 0.0),
    4: (-1.2102, 8.90232e-02, -5.17466e-02, 4.06331e-01, -8.02296e-02, -1.95188e-01),
    5: (-1.37297, -4.89971e-02, 3.13834e-01, -7.63431e-02, 3.96914e-02, -3.6367e-02),
    6: (-42.7901, -1.57586e-02, 5.05811e-03, -1.34203e-03, 3.19065e-04, -3.42491e-05),
    7: (0.665512, -1.42947e-02, 3.92202e-04, 7.55476e-05, -4.41071e-05, 2.51814e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
