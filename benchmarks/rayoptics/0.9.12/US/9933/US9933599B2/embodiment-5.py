"""US9933599B2/embodiment-5: miniature camera lens, 5 elements, 2.965 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.965 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.019307, None),  # 1: stop
    (2.32518, 0.391589, (1.565, 58)),
    (6.2087, 0.356032, None),
    (2.30554, 0.2, (1.64, 23.8)),
    (2.00575, 0.137045, None),  # 5
    (2.25476, 0.2, (1.64, 23.8)),
    (2.79286, 0.226114, None),
    (-1.81072, 0.829463, (1.565, 58)),
    (-0.9229, 0.05, None),
    (0.96176, 0.306547, (1.64, 23.8)),  # 10
    (0.62698, 1.0, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.533901, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (3.63052, -7.99869e-02, -9.08808e-03, -1.63867e-01, 1.76316e-01, -1.32913e-01, -1.64504e-04),
    3: (-12.293494, -9.05202e-02, -3.40233e-02, -7.21529e-02, 5.72237e-02, -2.63241e-02, 1.36678e-04),
    4: (-24.094771, 9.78941e-02, -2.89132e-01, 1.55063e-01, -2.56871e-01, 1.4562e-01, -5.36682e-05),
    5: (-17.675801, 5.46104e-02, -1.01862e-01, -6.49375e-02, -1.67143e-02, 3.22926e-03, 1.59164e-02),
    6: (-30.329465, -3.21792e-02, -3.27792e-01, 1.09665e-01, 3.06568e-01, -3.08904e-01, 9.34031e-02),
    7: (-0.279206, -1.283e-01, -3.98238e-02, -3.40218e-02, 1.85097e-01, -1.32945e-01, 3.00399e-02),
    8: (-20.319197, -1.06418e-01, 2.42999e-01, -1.63965e-02, -1.83401e-01, 1.28372e-01, -2.7057e-02),
    9: (-2.878216, -8.44667e-02, 1.4315e-02, 1.91965e-03, 6.59564e-03, 3.68701e-03, -1.98523e-03),
    10: (-5.265559, -5.09866e-02, -1.34701e-02, 4.43731e-03, 6.20683e-04, -8.28726e-04, 1.46033e-04),
    11: (-3.700792, -6.93837e-02, 1.0088e-02, -1.43012e-03, 5.3905e-06, 4.36688e-06, -2.92084e-09),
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
