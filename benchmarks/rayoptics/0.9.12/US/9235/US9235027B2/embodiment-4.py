"""US9235027B2/embodiment-4: miniature camera lens, 6 elements, 3.71 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.71 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.604, 0.509, (1.553, 56.5)),  # 1
    (20.208, 0.0, None),
    (0.0, 0.168, None),  # 3: stop
    (-98.77, 0.22, (1.634, 23.8)),
    (3.604, 0.359, None),  # 5
    (154.876, 0.594, (1.553, 56.5)),
    (-2.938, 0.326, None),
    (-0.755, 0.288, (1.634, 23.8)),
    (-1.142, 0.033, None),
    (1.298, 0.419, (1.553, 56.5)),  # 10
    (3.873, 0.566, None),
    (-3.146, 0.28, (1.553, 56.5)),
    (5.794, 0.4, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.365, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22864, -4.5632e-03, 1.2839e-02, -5.8135e-02, 2.6092e-02, -2.4451e-02, 1.0371e-02, -2.9228e-02),
    2: (-1.0, -7.7685e-02, 9.7848e-02, -2.4352e-01, 2.5818e-01, -6.9618e-02, -1.8694e-01, 1.2812e-01),
    4: (-1.0, -9.4644e-02, 2.3666e-01, -1.5273e-01, -2.1242e-02, 1.7184e-01, -1.6488e-01, 6.8948e-02),
    5: (-5.0497, -3.2767e-02, 2.085e-01, -9.168e-02, -1.7698e-02, 6.7782e-02, 7.6518e-02, -8.1474e-02),
    6: (-1.0, -1.325e-01, -1.1137e-02, -8.129e-02, 4.7686e-02, -2.3688e-02, 5.8306e-03, 5.73e-02),
    7: (4.3178, -5.5495e-02, 3.645e-02, -1.505e-01, 2.1189e-01, -1.8264e-01, 1.0221e-01, -2.3803e-02),
    8: (-3.589, -2.9925e-02, 2.6697e-02, 1.136e-02, -2.3315e-03, 3.4301e-04, -7.259e-04, -8.9418e-04),
    9: (-1.0059, 8.6051e-02, -1.161e-02, 1.7268e-02, -4.4581e-03, -4.365e-04, 7.9665e-05, 0.0),
    10: (-10.269, 4.7462e-02, -1.4026e-01, 1.0694e-01, -5.2631e-02, 1.45e-02, -1.9555e-03, 1.0293e-04),
    11: (0.27438, 2.9842e-02, -1.1828e-01, 7.77e-02, -3.0156e-02, 7.2452e-03, -9.8547e-04, 5.7138e-05),
    12: (0.15879, -9.9905e-03, -6.0728e-02, 5.4539e-02, -1.8125e-02, 3.0389e-03, -2.5353e-04, 8.1499e-06),
    13: (-1.0, -6.5067e-02, -1.3044e-02, 2.269e-02, -9.5138e-03, 1.8982e-03, -1.8077e-04, 6.5793e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
