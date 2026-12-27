"""US10444471B2/embodiment-7: miniature camera lens, 7 elements, 3.92 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.92 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.56, None),  # 1: stop
    (1.808, 0.806, (1.545, 56.1)),
    (4.239, 0.139, None),
    (2.32, 0.225, (1.669, 19.5)),
    (2.058, 0.197, None),  # 5
    (0.0, 0.107, None),
    (7.89, 0.469, (1.544, 56)),
    (-4.429, 0.035, None),
    (-4.312, 0.27, (1.669, 19.5)),
    (29.77, 0.228, None),  # 10
    (4.954, 0.304, (1.669, 19.5)),
    (2.096, 0.077, None),
    (2.383, 0.484, (1.639, 23.5)),
    (-2.249, 0.245, None),
    (48.176, 0.34, (1.584, 28.2)),  # 15
    (1.306, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.439, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0159, 2.1848e-02, -1.6048e-02, 4.3318e-02, -4.821e-02, 2.5967e-02, -5.6994e-03, 0.0, 0.0, 0.0),
    3: (-28.585, -1.0209e-01, 1.3975e-01, -1.3436e-01, 8.4958e-02, -3.2516e-02, 5.0441e-03, 0.0, 0.0, 0.0),
    4: (-4.9104, -2.587e-01, 2.412e-01, -1.414e-01, 8.5647e-02, -4.591e-02, 1.1567e-02, 0.0, 0.0, 0.0),
    5: (-6.8794, -1.3775e-01, 1.4557e-01, -1.4234e-01, 1.8637e-01, -1.4328e-01, 4.2327e-02, 0.0, 0.0, 0.0),
    7: (36.709, -4.2867e-02, -6.6918e-02, 5.8656e-02, -1.025e-01, 7.3853e-02, -2.1354e-02, 0.0, 0.0, 0.0),
    8: (-11.783, 1.423e-01, -8.5812e-01, 1.7547e+00, -1.9618e+00, 1.0898e+00, -2.3707e-01, 0.0, 0.0, 0.0),
    9: (4.818, 1.0383e-01, -7.144e-01, 1.4665e+00, -1.4092e+00, 5.4601e-01, 1.5713e-02, -4.3769e-02, 0.0, 0.0),
    10: (0.0, -5.4918e-02, -9.442e-02, 1.6461e-01, -9.6119e-02, 4.0024e-03, 8.1313e-03, 0.0, 0.0, 0.0),
    11: (4.1643, -2.5693e-01, 4.6403e-01, -7.0368e-01, 6.056e-01, -2.8969e-01, 6.5483e-02, -4.7373e-03, 0.0, 0.0),
    12: (-9.0454, -3.5064e-01, 4.2418e-01, -5.0627e-01, 3.5973e-01, -1.3773e-01, 2.7092e-02, -2.1737e-03, 0.0, 0.0),
    13: (0.0099022, -6.3406e-02, -1.1293e-01, 2.0034e-01, -2.7104e-01, 1.7606e-01, -5.6172e-02, 8.5885e-03, -4.6651e-04, -7.9672e-06),
    14: (-26.688, 9.687e-02, -2.7847e-02, -4.3097e-02, 1.2654e-02, 8.4069e-03, -4.8906e-03, 8.9315e-04, -5.5293e-05, -2.09e-07),
    15: (-62.843, -2.9625e-01, 7.8742e-02, 4.9195e-02, -3.6874e-02, 1.0862e-02, -1.814e-03, 1.8337e-04, -1.0737e-05, 2.8588e-07),
    16: (-7.7941, -2.1059e-01, 1.497e-01, -7.704e-02, 2.7206e-02, -6.3081e-03, 9.1389e-04, -7.7459e-05, 3.4147e-06, -5.8205e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
