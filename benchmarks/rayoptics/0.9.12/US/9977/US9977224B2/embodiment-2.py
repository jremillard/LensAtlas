"""US9977224B2/embodiment-2: miniature camera lens, 6 elements, 5.75 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.75 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.071, 1.759, (1.545, 56)),  # 1
    (-5.479, 0.117, None),
    (0.0, 0.035, None),  # 3: stop
    (-2.708, 0.175, (1.671, 19.5)),
    (-7.118, 0.051, None),  # 5
    (4.159, 0.342, (1.535, 55.8)),
    (2.693, 0.971, None),
    (59.577, 0.22, (1.671, 19.5)),
    (19.596, 0.08, None),
    (-8.075, 0.438, (1.535, 55.8)),  # 10
    (10.282, 0.09, None),
    (5.078, 0.771, (1.671, 19.5)),
    (5.75, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.425, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1052, 1.3724e-02, -1.8086e-03, 1.1716e-03, -1.1601e-04, -3.4833e-05, 0.0, 0.0),
    2: (6.281, 8.7611e-02, -5.2441e-02, 1.9064e-02, -3.7219e-03, 3.148e-04, 0.0, 0.0),
    4: (-22.955, 2.3258e-01, -2.0858e-01, 9.7512e-02, -2.113e-02, 1.802e-03, 0.0, 0.0),
    5: (0.81165, 3.6599e-01, -2.2855e-01, 2.4594e-02, 3.75e-02, -7.9553e-03, 0.0, 0.0),
    6: (-73.611, 1.8303e-01, -4.7103e-02, -8.679e-02, 7.3768e-02, -1.4003e-02, -4.0795e-04, 0.0),
    7: (-19.149, 7.2903e-02, 2.8313e-04, -5.5405e-02, 3.9495e-02, -9.7164e-03, 0.0, 0.0),
    8: (90.0, -1.5262e-01, 5.8495e-02, -1.3748e-01, 1.4137e-01, -9.8514e-02, 1.9012e-02, 5.4173e-03),
    9: (-90.0, -2.9146e-01, 3.1012e-01, -3.3466e-01, 2.5535e-01, -1.1269e-01, 2.1501e-02, 1.6089e-05),
    10: (-18.93, -1.8761e-01, 2.3019e-01, -2.2415e-01, 1.7453e-01, -7.7923e-02, 1.3478e-02, 0.0),
    11: (1.6677, -2.6878e-02, -1.7264e-02, 2.4479e-02, -1.3402e-02, 3.3993e-03, -3.4839e-04, 0.0),
    12: (-15.018, -8.07e-02, -2.247e-03, 4.2119e-02, -2.7334e-02, 8.032e-03, -1.1457e-03, 6.3286e-05),
    13: (4.9481, -9.1967e-02, 2.939e-02, -1.4276e-02, 7.0421e-03, -2.1909e-03, 3.4772e-04, -2.1861e-05),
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
