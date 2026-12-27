"""US9606326B2/embodiment-3: miniature camera lens, 6 elements, 4.571 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.571 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.0849, None),  # 1: stop
    (2.5793, 0.6055, (1.565, 58)),
    (7.7349, 0.5564, None),
    (5.5563, 0.2534, (1.65, 21.4)),
    (2.8883, 0.2687, None),  # 5
    (7.7287, 0.5371, (1.565, 58)),
    (-22.865, 0.6799, None),
    (-4.6625, 0.743, (1.565, 58)),
    (-1.9625, 0.05, None),
    (2.4146, 0.4643, (1.583, 30.2)),  # 10
    (1.7825, 0.7991, None),
    (2.0782, 0.397, (1.565, 54.5)),
    (1.3663, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.4431, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.196533, 4.02643e-03, 2.33677e-03, -4.08952e-04, 2.39995e-04, 0.0, 0.0),
    3: (-50.0, 1.01346e-02, -2.97144e-03, 9.68127e-04, -3.26728e-04, 0.0, 0.0),
    4: (-19.775218, -7.12842e-02, 1.97598e-02, -6.82133e-03, 7.49214e-04, 0.0, 0.0),
    5: (1.561681, -9.42867e-02, 2.90022e-02, -8.97945e-03, 1.0291e-03, 0.0, 0.0),
    6: (-0.645552, -2.5992e-02, 1.15767e-03, -3.03955e-04, -6.12846e-04, 0.0, 0.0),
    7: (-10.087519, -2.49073e-02, -2.65177e-05, 3.59591e-04, -4.70556e-04, 0.0, 0.0),
    8: (-12.651135, -2.97957e-02, 1.62635e-03, 5.92979e-04, -1.40451e-05, 3.59732e-05, -3.20303e-06),
    9: (-1.071704, -5.02971e-03, -1.65609e-04, -3.52584e-04, 1.88628e-04, 5.93457e-07, -1.15153e-07),
    10: (-1.802359, -3.21911e-02, 1.88532e-03, 1.42533e-04, -1.6138e-04, 4.8416e-06, -2.68869e-07),
    11: (-2.574175, -2.24849e-02, 6.07302e-04, -3.45323e-05, -6.02912e-06, -1.08511e-07, -9.4293e-09),
    12: (-11.604089, -4.55339e-02, 3.49582e-03, -3.18085e-05, -2.61111e-05, 0.0, 0.0),
    13: (-5.450052, -2.71208e-02, 1.10653e-03, 4.77116e-05, -1.01928e-06, 0.0, 0.0),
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
