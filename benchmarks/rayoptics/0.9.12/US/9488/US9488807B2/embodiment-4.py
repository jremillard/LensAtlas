"""US9488807B2/embodiment-4: miniature camera lens, 5 elements, 5.45 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.45 / 1.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.06, None),  # 1: stop
    (2.444, 1.513, (1.537, 55.9)),
    (4.45, 0.237, None),
    (2.049, 0.33, (1.62, 23.5)),
    (2.197, 0.895, None),  # 5
    (-10.805, 1.117, (1.527, 55.7)),
    (-14.448, 0.096, None),
    (4.455, 0.886, (1.527, 55.7)),
    (-2.956, 0.302, None),
    (-2.447, 0.5, (1.527, 55.7)),  # 10
    (3.839, 0.2, None),
    (0.0, 0.21, (1.51, 64.2)),
    (0.0, 0.576, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.4826, 2.1799e-02, -4.3923e-03, 4.3601e-03, -2.4011e-03, 7.713e-04, -1.2874e-04, 8.9518e-06),
    3: (4.341, -5.3373e-02, 2.7763e-02, -2.1596e-02, 1.3397e-02, -5.2894e-03, 1.1264e-03, -1.0049e-04),
    4: (-3.8793, -1.4105e-02, -2.0189e-02, 1.185e-02, -4.8899e-03, 2.2588e-03, -6.7002e-04, 7.9298e-05),
    5: (-7.8125, 6.4727e-02, -7.921e-02, 5.5246e-02, -2.853e-02, 1.1602e-02, -2.9846e-03, 3.472e-04),
    6: (44.93, -2.1914e-02, 9.0652e-03, -1.374e-02, 8.0386e-03, -2.5292e-03, 2.5915e-04, 2.5836e-05),
    7: (42.367, -1.0322e-01, 3.3571e-02, -5.2703e-03, -2.6707e-03, 1.7615e-03, -4.1129e-04, 3.7411e-05),
    8: (0.92265, -7.8138e-02, 3.8382e-02, -2.4231e-02, 1.102e-02, -3.527e-03, 6.0585e-04, -3.9919e-05),
    9: (-0.79389, 8.5059e-02, -5.3686e-02, 2.5398e-02, -8.2308e-03, 1.5459e-03, -1.504e-04, 5.9147e-06),
    10: (-11.493, -7.17e-02, 2.0679e-02, -4.3508e-04, -5.8019e-04, 1.0295e-04, -7.6917e-06, 2.3599e-07),
    11: (0.50656, -7.6871e-02, 2.7449e-02, -8.0769e-03, 1.5812e-03, -1.909e-04, 1.2663e-05, -3.5629e-07),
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
