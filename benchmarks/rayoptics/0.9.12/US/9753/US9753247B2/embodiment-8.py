"""US9753247B2/embodiment-8: miniature camera lens, 4 elements, 4.08 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.08 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.456, 0.576, (1.544, 55.9)),  # 1
    (-9.492, -0.025, None),
    (0.0, 0.705, None),  # 3: stop
    (-0.618, 0.314, (1.65, 21.4)),
    (-1.064, 0.101, None),  # 5
    (1.222, 0.517, (1.544, 55.9)),
    (2.728, 0.218, None),
    (-196.078, 0.613, (1.535, 55.7)),
    (-31.437, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.534, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -5.549e-02, -4.4311e-02, -2.7711e-02, -6.3651e-02, 0.0, 0.0),
    2: (-3.5724, -1.393e-01, -8.6442e-02, 4.1343e-02, 2.3308e-03, 0.0, 0.0),
    4: (-2.9544, -4.6694e-01, 7.3405e-01, 2.701e-01, -6.1656e-01, 1.2522e-02, 6.4333e-04),
    5: (-0.92298, -2.9457e-02, 2.981e-01, 1.2669e-01, -1.4896e-01, -1.3754e-02, 4.6965e-03),
    6: (-10.0, 8.0993e-03, -4.2436e-03, 2.7266e-03, -3.9808e-04, -4.2901e-05, 0.0),
    7: (-6.9448, -1.2939e-02, 1.0595e-02, -4.3703e-03, 7.3595e-04, -9.2498e-05, 0.0),
    8: (-10.0, 5.8031e-02, -6.1571e-03, -1.323e-03, 5.4762e-04, -7.4937e-05, 0.0),
    9: (-10.0, 1.8161e-02, 7.9699e-04, 9.7079e-04, 1.0803e-05, -4.7852e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
