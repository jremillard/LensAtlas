"""US10302916B2/embodiment-5: miniature camera lens, 4 elements, 3.3 mm, f/1.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.3 / 1.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.233, None),  # 1: stop
    (2.412, 0.639, (1.619, 23.5)),
    (6.71, 0.539, None),
    (4.338, 0.29, (1.536, 55.9)),
    (5.732, 0.681, None),  # 5
    (-0.929, 0.459, (1.619, 23.5)),
    (-1.109, 0.035, None),
    (1.322, 0.734, (1.619, 23.5)),
    (1.559, 1.0, None),
    (0.0, 0.3, (1.51, 64.2)),  # 10
    (0.0, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-16.997, 1.1624e-01, -9.0874e-02, 2.59e-02, 4.5859e-03, -6.0325e-03, 0.0, 0.0),
    3: (4.8746, -4.1969e-02, -1.9602e-03, -2.4105e-02, 1.2556e-02, -2.9588e-03, 0.0, 0.0),
    4: (6.0, 8.7397e-02, -4.2575e-01, 4.5594e-01, -3.727e-01, 1.6576e-01, -2.7609e-02, 0.0),
    5: (-90.0, 2.0985e-01, -4.175e-01, 3.3986e-01, -1.6065e-01, 1.8274e-02, 1.2137e-02, -3.105e-03),
    6: (-0.93842, 4.2366e-01, -5.4018e-01, 4.2326e-01, -1.7634e-01, 3.8356e-02, -2.6452e-03, -2.9845e-04),
    7: (-0.59125, 1.5695e-01, -2.62e-01, 4.0996e-01, -4.0827e-01, 2.3902e-01, -6.8639e-02, 7.5408e-03),
    8: (-4.2599, -1.5673e-02, -1.5778e-02, 1.8289e-02, -9.6557e-03, 2.7672e-03, -4.0577e-04, 2.3531e-05),
    9: (-0.59633, -1.6867e-01, 8.0447e-02, -3.9494e-02, 1.2761e-02, -2.551e-03, 2.8521e-04, -1.4025e-05),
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
