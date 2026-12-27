"""US9599793B2/embodiment-5: miniature camera lens, 6 elements, 3.829 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.829 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19934, None),  # 1: stop
    (2.48458, 0.347651, (1.565, 58)),
    (8.36077, 0.293601, None),
    (-4.94937, 0.23, (1.583, 30.2)),
    (-5.79969, 0.211262, None),  # 5
    (10.20297, 0.23, (1.65, 21.4)),
    (3.5127, 0.0725, None),
    (4.0967, 0.458574, (1.565, 58)),
    (-18.0776, 0.498936, None),
    (-2.4555, 1.189357, (1.565, 58)),  # 10
    (-1.16557, 0.130122, None),
    (2.80371, 0.76562, (1.583, 30.2)),
    (1.03137, 1.0, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.36424, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.298197, 7.39343e-03, 5.06119e-03, 1.71347e-04, -2.25134e-04, 0.0, 0.0),
    3: (50.0, -1.76294e-02, -4.44747e-03, 1.54839e-03, -6.26205e-03, 0.0, 0.0),
    4: (12.871806, -4.48912e-02, -4.348e-04, 7.37143e-03, -1.74412e-02, 0.0, 0.0),
    5: (20.979634, -8.00832e-02, 8.65855e-03, -1.7039e-03, -7.7247e-03, 0.0, 0.0),
    6: (-31.77981, -1.05376e-01, 6.03692e-03, -1.18431e-02, -5.80567e-03, 0.0, 0.0),
    7: (-34.010909, -3.56502e-02, 9.64506e-03, -4.24801e-03, 1.64787e-04, 0.0, 0.0),
    8: (-50.0, -2.73951e-02, 7.53633e-04, 1.12112e-03, -8.61837e-04, 1.08529e-04, -3.58395e-05),
    9: (3.519367, -2.27306e-02, -1.401e-03, -2.25616e-03, 7.18839e-04, 0.0, 0.0),
    10: (-4.814215, -2.47543e-02, 2.86671e-03, 1.41872e-04, 2.74726e-04, 2.49954e-05, 1.51466e-05),
    11: (-2.187072, -3.01374e-02, 3.69068e-04, -3.05762e-04, -4.5142e-05, 0.0, 0.0),
    12: (-22.179587, -2.02526e-02, -1.18643e-03, -1.98851e-04, 4.69571e-05, 9.61642e-06, -2.53001e-06),
    13: (-4.527632, -2.05844e-02, 2.44948e-03, -2.49597e-04, 4.82476e-06, 7.54817e-07, -4.81098e-08),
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
