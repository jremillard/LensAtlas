"""US8724238B2/embodiment-10: miniature camera lens, 5 elements, 3.32 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.32 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.229, None),  # 1: stop
    (1.222, 0.565, (1.544, 55.9)),
    (3.905, 0.191, None),
    (4.331, 0.272, (1.64, 23.3)),
    (1.584, 0.172, None),  # 5
    (-9.701, 0.421, (1.544, 55.9)),
    (-0.796, 0.131, None),
    (-0.76, 0.355, (1.64, 23.3)),
    (-0.957, 0.5, None),
    (-1.191, 0.476, (1.544, 55.9)),  # 10
    (0.0, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21192, -1.5519e-02, 1.6082e-01, -5.1024e-01, 8.7947e-01, -4.8148e-01, -2.5526e-01, 0.0),
    3: (0.51611, -1.3115e-01, -8.5401e-05, 1.0426e-01, -8.4881e-01, 4.1093e-01, -5.8443e-01, 0.0),
    4: (-20.0, -6.4461e-01, 3.5622e-01, -1.1973e+00, 1.0699e+00, 4.5299e-01, -1.2299e+00, 0.0),
    5: (-0.84038, -4.1665e-01, 4.0864e-01, -4.1033e-01, -2.9789e-01, 9.4071e-01, -1.2521e-01, 0.0),
    6: (-1.0, 4.683e-04, 4.1621e-01, -5.7889e-02, -4.3098e-01, -1.1999e+00, 3.4584e+00, -2.1947e+00),
    7: (-0.62424, 6.8473e-01, -1.5513e-01, 1.6406e-01, 3.0853e-01, -3.9661e-01, 1.3289e-01, -9.6026e-02),
    8: (-2.0898, 7.6667e-01, -8.183e-01, 8.5486e-01, -6.5767e-01, 1.3788e-01, 1.8381e-01, -1.1976e-01),
    9: (-1.0377, 3.732e-01, -2.0792e-01, 1.7355e-01, 4.4947e-02, -8.1593e-02, -4.4071e-02, 3.3142e-02),
    10: (-4.312, -1.0708e-01, 1.0374e-01, -1.1503e-01, 5.6438e-02, 2.9625e-02, -2.9793e-02, 6.1109e-03),
    11: (-1.0, -4.3022e-02, 2.3964e-02, -2.9141e-02, 1.3299e-02, -1.6211e-03, -5.7057e-04, 1.5325e-04),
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
