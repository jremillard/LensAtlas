"""US9274310B1/embodiment-7: miniature camera lens, 3 elements, 2.076 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.076 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.17, 0.32, (1.544, 55.9)),  # 1: stop
    (3.1, 0.54, None),
    (-2.55, 0.74, (1.544, 55.9)),
    (-0.62, 0.03, None),
    (0.98, 0.26, (1.607, 26.6)),  # 5
    (0.43, 0.35, None),
    (0.0, 0.61, (1.517, 64.2)),
    (0.0, 0.23, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.2246, 6.2149e-01, -6.9337e-01, 1.501e+00, -9.2294e-01, -3.96e-02, 1.5917e-01, 0.0),
    2: (13.686, 1.0947e-01, 6.5161e-02, 1.1373e+00, -1.0081e+00, 7.9561e-01, -6.8065e-06, 0.0),
    3: (-4.3706, -3.7852e-02, -1.0806e+00, 1.0263e+00, 7.0516e-01, 7.0256e-01, -6.5012e-01, 0.0),
    4: (-3.4106, -5.4883e-01, 6.1699e-01, -1.1971e+00, 1.188e+00, -6.4657e-01, 6.1851e-01, 0.0),
    5: (-18.079, -5.2449e-01, 3.9594e-02, 4.6595e-01, -3.1272e-01, 5.0494e-02, -1.1235e-03, 0.0),
    6: (-4.1534, -4.1794e-01, 3.9702e-01, -2.6307e-01, 1.1131e-01, -2.3385e-02, 5.6122e-04, 2.3182e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
