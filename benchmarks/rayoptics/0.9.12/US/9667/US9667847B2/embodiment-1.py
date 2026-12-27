"""US9667847B2/embodiment-1: miniature camera lens, 4 elements, 3.84 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.84 / 2.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.302, None),  # 1: stop
    (1.163, 0.644, (1.514, 56.8)),
    (-5.934, 0.05, None),
    (4.359, 0.331, (1.65, 21.5)),
    (1.31, 1.102, None),  # 5
    (-6.264, 0.521, (1.65, 21.5)),
    (-2.224, 0.123, None),
    (-0.96, 0.382, (1.514, 56.8)),
    (-2.466, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.3528, 1.6123e-01, 2.1175e-04, -1.8619e-01, 3.4044e-01, -2.3688e-01, -1.0394e-01),
    3: (18.897, -3.9801e-03, 1.8424e-01, -6.551e-01, 1.0589e+00, -1.1615e+00, 5.1454e-01),
    4: (-50.0, -4.6769e-02, 2.5042e-01, -4.6205e-01, 4.1566e-01, -6.4786e-02, 1.4934e-02),
    5: (-0.44938, -5.0144e-02, 1.0705e-01, 1.8165e+00, -8.4125e+00, 1.899e+01, -1.5029e+01),
    6: (16.167, -2.8189e-01, -2.7193e-02, -4.0635e-01, -1.0824e-01, -3.8909e-01, 7.9982e-01),
    7: (0.92113, -1.1466e-01, 6.2295e-01, -2.8704e+00, 5.4758e+00, -5.3546e+00, 2.1319e+00),
    8: (-0.17795, 6.1855e-01, -5.1667e-01, -8.5501e-01, 3.648e+00, -4.3942e+00, 1.8837e+00),
    9: (-48.785, 8.3284e-02, -3.8602e-01, 4.2455e-01, -2.1659e-01, 1.8336e-02, 9.4135e-03),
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
