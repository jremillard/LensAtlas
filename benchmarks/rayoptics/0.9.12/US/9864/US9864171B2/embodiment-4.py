"""US9864171B2/embodiment-4: miniature camera lens, 5 elements, 5.43 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.43 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.501, 0.938, (1.544, 55.9)),  # 1
    (20.561, 0.091, None),
    (0.0, 0.05, None),  # 3: stop
    (11.837, 0.2, (1.65, 21.4)),
    (2.694, 0.225, None),  # 5
    (9.103, 0.908, (1.639, 23.5)),
    (7.117, 0.711, None),
    (-85.231, 0.552, (1.544, 55.9)),
    (3.772, 0.086, None),
    (33.31, 0.7, (1.639, 23.5)),  # 10
    (-51.026, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.21294, 3.1247e-03, 6.2359e-03, -3.9445e-04, -1.3298e-03, 1.8566e-03, 0.0, 0.0),
    2: (87.422, -8.8861e-02, 2.2962e-01, -2.2481e-01, 1.0254e-01, -1.082e-02, -5.0918e-03, 0.0),
    4: (35.541, -2.7309e-01, 9.2683e-01, -1.2703e+00, 9.6339e-01, -3.7282e-01, 4.082e-02, 0.0),
    5: (1.7656, -2.6548e-01, 9.8791e-01, -1.3477e+00, 1.2262e+00, -4.6229e-01, 0.0, 0.0),
    6: (11.446, -9.9085e-02, 8.4677e-02, 2.6062e-01, -5.9796e-01, 6.0925e-01, -2.3486e-01, 0.0),
    7: (37.524, -4.4817e-02, 3.1081e-02, 4.7386e-02, -1.0297e-01, 1.1701e-01, -5.2777e-02, -9.8232e-04),
    8: (-90.0, -1.5622e-01, -5.3347e-02, 5.647e-02, -1.067e-03, 1.2946e-04, 2.6063e-04, 7.6843e-05),
    9: (1.1361, -1.3659e-01, 1.0838e-03, 4.1971e-02, -3.0126e-02, 1.0061e-02, -1.6228e-03, -2.8391e-05),
    10: (90.0, -9.0793e-02, 9.3259e-02, -4.9791e-02, 1.2831e-02, -2.0463e-03, 2.2459e-04, 0.0),
    11: (-84.0, -8.2599e-02, 5.8518e-02, -2.1863e-02, 3.7209e-03, -2.9155e-04, -5.5992e-06, 2.3872e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
