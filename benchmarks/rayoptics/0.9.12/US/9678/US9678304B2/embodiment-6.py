"""US9678304B2/embodiment-6: miniature camera lens, 5 elements, 3.031 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.031 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.41204, 0.536743, (1.565, 54.5)),  # 1
    (5.64356, 0.330322, None),
    (0.0, 0.092045, None),  # 3: stop
    (-7.47408, 0.339509, (1.565, 58)),
    (-8.75086, 0.094158, None),  # 5
    (5.48539, 0.479448, (1.565, 58)),
    (57.85689, 0.171538, None),
    (-2.6889, 1.609274, (1.565, 58)),
    (-1.11465, 0.05, None),
    (1.70539, 0.6243, (1.65, 21.4)),  # 10
    (0.83871, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.296081, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.097518, 2.18798e-02, 1.95721e-02, -3.18822e-02, 2.92619e-02, -1.39023e-02, 2.24076e-03),
    2: (15.032437, 1.24361e-03, -3.31152e-02, 4.18387e-02, -4.95891e-02, 2.6127e-02, -5.44577e-03),
    4: (23.683362, -4.19787e-02, 2.15481e-02, -4.12985e-02, 6.40815e-02, -1.01744e-01, 4.69041e-02),
    5: (-41.499327, -2.10756e-01, 1.24737e-01, -4.99762e-02, -3.21162e-03, -1.71623e-02, -3.2613e-03),
    6: (2.148233, -2.41128e-01, 4.91267e-02, -4.92405e-02, -6.31572e-02, 1.77265e-01, -1.53083e-01),
    7: (-50.0, -2.02558e-02, -9.78033e-02, 5.04992e-03, 2.05081e-02, -1.29415e-02, 1.76905e-03),
    8: (-1.412699, 2.34685e-02, -2.16672e-02, -7.63068e-02, 3.09847e-02, 1.79622e-02, -8.18674e-03),
    9: (-1.313853, 2.18845e-02, -9.9243e-03, -4.75531e-03, 9.11893e-04, 6.15568e-04, -1.44759e-04),
    10: (-13.468433, -8.35862e-03, -8.87953e-03, 2.3989e-03, -3.56695e-04, 2.19189e-05, 2.91555e-09),
    11: (-4.103188, -2.37305e-02, 3.46142e-03, -3.72557e-04, 7.79646e-06, 1.22107e-06, -5.96751e-08),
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
