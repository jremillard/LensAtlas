"""US10306031B2/embodiment-3: miniature camera lens, 4 elements, 8.93 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.93 / 2.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.573, None),  # 1: stop
    (2.333, 1.746, (1.497, 81.3)),
    (45.014, 0.282, None),
    (200.0, 0.35, (1.642, 22.5)),
    (4.364, 0.682, None),  # 5
    (-228.153, 0.756, (1.639, 23.5)),
    (-2.821, 0.2, None),
    (-1.117, 0.422, (1.614, 26)),
    (-2.043, 3.8, None),
    (0.0, 0.21, (1.617, 64.2)),  # 10
    (0.0, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.40757, -7.3272e-04, 2.0606e-03, -2.814e-03, 9.91e-04, -2.0853e-04, 0.0, 0.0),
    3: (90.0, 4.9484e-02, -3.9739e-02, -8.9969e-03, 1.2248e-02, -3.6259e-03, 3.7141e-04, 0.0),
    4: (-90.0, 1.7161e-01, -1.5337e-01, 9.3862e-02, -4.6353e-02, 1.485e-02, -1.7696e-03, 0.0),
    5: (10.006, 1.1922e-01, -1.0576e-01, 2.6762e-02, 3.7538e-02, -3.9876e-02, 1.1995e-02, 0.0),
    6: (-90.0, -6.4318e-02, -1.3826e-02, -6.3272e-02, 7.6501e-02, -5.3732e-02, 1.4729e-02, 0.0),
    7: (2.1907, -5.0907e-02, 2.8708e-02, -6.637e-02, 6.9334e-02, -3.3311e-02, 7.0141e-03, 0.0),
    8: (-0.51087, 1.3009e-01, 4.1305e-02, -1.0991e-01, 1.1031e-01, -5.8855e-02, 1.801e-02, -2.2589e-03),
    9: (0.22842, 9.8594e-02, 1.0112e-02, -4.2466e-02, 3.2384e-02, -1.4593e-02, 3.8247e-03, -4.2467e-04),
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
