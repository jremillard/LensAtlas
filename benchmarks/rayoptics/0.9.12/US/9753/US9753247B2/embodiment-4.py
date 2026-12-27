"""US9753247B2/embodiment-4: miniature camera lens, 4 elements, 4.42 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.42 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.018, 0.3, (1.544, 55.9)),  # 1
    (15.556, -0.028, None),
    (0.0, 0.864, None),  # 3: stop
    (-0.744, 0.35, (1.65, 21.4)),
    (-1.01, 0.07, None),  # 5
    (1.554, 0.84, (1.544, 55.9)),
    (465.116, 0.091, None),
    (-3.359, 0.826, (1.64, 23.3)),
    (88.106, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.968, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.7746, -5.4743e-02, -8.654e-02, 8.2441e-03, -6.4943e-02, 0.0, 0.0),
    2: (-10.0, -1.2101e-01, -6.991e-02, -3.2671e-02, 1.2589e-02, 0.0, 0.0),
    4: (-2.3461, -1.1896e-01, -2.7548e-02, 3.3012e-01, -1.7093e-01, 1.2268e-02, -2.9553e-03),
    5: (-2.4089, -9.5718e-02, 3.0334e-02, 1.264e-01, -5.5507e-02, 2.0941e-03, -2.0998e-05),
    6: (-6.1682, 1.0247e-02, -9.3197e-03, 3.3709e-03, -3.1794e-04, 0.0, 0.0),
    7: (-1.0, -1.677e-02, 1.6205e-02, -5.745e-03, 9.4727e-04, 0.0, 0.0),
    8: (-9.9064, 8.7957e-02, -1.4411e-02, -7.4225e-04, 3.8013e-04, 0.0, 0.0),
    9: (-1.0, 7.1112e-02, -8.5486e-03, -1.4382e-03, 3.2663e-04, 0.0, 0.0),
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
