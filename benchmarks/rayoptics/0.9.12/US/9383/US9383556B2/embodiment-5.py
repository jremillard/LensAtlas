"""US9383556B2/embodiment-5: miniature camera lens, 4 elements, 5.39 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.39 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.247, None),  # 1: stop
    (1.793, 0.802, (1.544, 55.9)),
    (12.694, 0.441, None),
    (-1.727, 0.654, (1.65, 21.5)),
    (-2.609, 0.223, None),  # 5
    (-3.009, 0.474, (1.514, 56.8)),
    (-1.941, 1.432, None),
    (-2.511, 0.4, (1.535, 55.7)),
    (-7.435, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.736, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.49663, 2.3265e-02, -1.0216e-02, 3.799e-02, -4.3756e-02, 2.4369e-02, -5.7362e-03, 0.0),
    3: (-90.0, 6.1346e-03, -2.5845e-02, 2.3079e-02, -2.6499e-02, 4.3648e-03, 0.0, 0.0),
    4: (-0.94734, 2.7577e-04, 4.5001e-02, -1.2782e-01, 1.3894e-01, -5.3883e-02, 0.0, 0.0),
    5: (-32.63, -1.4485e-01, 3.0085e-01, -3.3148e-01, 2.1182e-01, -6.7546e-02, 1.0981e-02, 0.0),
    6: (1.2246, 4.544e-02, -2.6595e-02, 6.8031e-02, -7.9894e-02, 2.9612e-02, -2.351e-03, 0.0),
    7: (-14.26, -1.7018e-01, 2.0725e-01, -1.574e-01, 9.1873e-02, -4.0515e-02, 1.0484e-02, -1.1102e-03),
    8: (-0.90956, 3.747e-02, -3.4606e-03, -1.6441e-03, 2.0051e-04, 3.6204e-05, -3.9025e-06, 0.0),
    9: (-90.0, -2.3454e-03, 2.9832e-03, -1.5971e-03, -3.7747e-05, 1.0269e-04, -1.8484e-05, 1.1126e-06),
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
