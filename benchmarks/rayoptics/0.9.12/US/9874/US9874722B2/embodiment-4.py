"""US9874722B2/embodiment-4: miniature camera lens, 5 elements, 3.11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.22952, None),  # 1: stop
    (1.85543, 0.323351, (1.565, 58)),
    (4.02259, 0.451954, None),
    (13.22816, 0.2, (1.65, 21.4)),
    (5.76987, 0.063866, None),  # 5
    (14.30372, 0.813297, (1.565, 58)),
    (-7.51537, 0.440432, None),
    (3.9112, 0.664104, (1.583, 30.2)),
    (-1.78697, 0.423446, None),
    (-1.69555, 0.384614, (1.632, 23.4)),  # 10
    (3.94917, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.329249, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.81056, -8.08919e-03, 6.16441e-02, -1.34347e-01, 1.66548e-01, -1.00744e-01, 2.28465e-02),
    3: (6.920254, 1.66907e-02, -7.37384e-02, 1.5504e-01, -1.63622e-01, 5.75888e-02, -1.16382e-02),
    4: (-50.0, -9.41408e-02, -9.33631e-02, 6.32463e-02, 4.55174e-04, -9.90199e-02, 2.19684e-02),
    5: (22.219487, -6.59309e-02, -1.18278e-01, 1.62882e-01, -1.23873e-01, 5.03186e-02, -8.64796e-03),
    6: (50.0, -2.45875e-02, -3.6365e-02, 3.45634e-02, 2.49263e-03, -9.62709e-03, 2.47321e-03),
    7: (13.90358, -7.68123e-02, -1.25192e-02, 1.82598e-02, -1.46102e-02, 3.06895e-03, 3.15123e-04),
    8: (2.080982, -7.53626e-02, 2.26118e-02, -1.5943e-02, 4.95408e-03, -1.65361e-03, 1.12446e-04),
    9: (-1.563385, 2.96645e-02, -2.49354e-02, 1.78544e-02, -7.9335e-03, 1.30293e-03, -2.73636e-05),
    10: (-0.358726, 1.23832e-02, -1.92842e-03, -1.12204e-02, 1.20226e-02, -3.72413e-03, 3.87876e-04),
    11: (-23.55212, 2.55146e-03, -1.3485e-02, 4.86038e-03, -8.55387e-04, 7.21051e-05, -2.40558e-06),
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
