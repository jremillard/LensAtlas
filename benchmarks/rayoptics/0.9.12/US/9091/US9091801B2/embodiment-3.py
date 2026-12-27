"""US9091801B2/embodiment-3: miniature camera lens, 5 elements, 3.88 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.88 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.741, 0.557, (1.544, 55.9)),
    (-61.335, 0.116, None),
    (-2.466, 0.31, (1.634, 23.8)),
    (-2.104, 0.1, None),  # 5
    (-18.868, 0.265, (1.65, 21.4)),
    (4.353, 0.445, None),
    (2.474, 0.48, (1.53, 55.8)),
    (2.772, 0.597, None),
    (2.195, 0.7, (1.535, 55.7)),  # 10
    (1.43, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.4453, 2.6148e-03, 6.7454e-02, -4.0649e-01, 5.9576e-01, -4.2755e-01, -2.9605e-02),
    3: (-1.0, -1.9374e-01, -1.5519e-01, 8.6949e-01, -1.8553e+00, 1.4329e+00, -2.668e-01),
    4: (5.6177, -6.8543e-02, 2.721e-01, 2.8104e-01, -1.4269e+00, 1.2075e+00, 0.0),
    5: (0.75879, 1.6607e-01, 1.2012e-01, -5.2587e-01, 2.3286e-01, 6.2874e-02, 0.0),
    6: (-15.0, 1.1211e-01, -1.1545e-01, -2.7913e-01, 2.7945e-01, -2.1689e-02, 0.0),
    7: (-15.0, -2.8887e-02, 9.1293e-02, -1.2598e-01, -1.4926e-02, 2.1114e-01, -1.0165e-01),
    8: (-1.0, -1.2097e-01, 8.8751e-02, -7.939e-02, 4.132e-02, -1.9357e-02, 4.2234e-03),
    9: (1.0705, -1.6065e-01, 1.1457e-01, -5.6335e-02, 9.9183e-03, 7.9241e-04, -3.8292e-04),
    10: (-0.44645, -2.4291e-01, 2.866e-02, 1.3594e-02, -3.1274e-03, -4.9431e-05, 2.3963e-05),
    11: (-0.83162, -2.1549e-01, 7.1212e-02, -1.9868e-02, 3.497e-03, -3.5292e-04, 1.5457e-05),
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
