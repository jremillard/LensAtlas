"""US9667847B2/embodiment-6: miniature camera lens, 4 elements, 4.62 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.62 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.217, 0.823, (1.528, 55.7)),  # 1
    (-2.589, -0.094, None),
    (0.0, 0.144, None),  # 3: stop
    (-4.044, 0.23, (1.621, 23.5)),
    (1.952, 1.567, None),  # 5
    (-2.037, 0.25, (1.621, 23.5)),
    (-1.655, 0.173, None),
    (-1.179, 0.3, (1.537, 55.9)),
    (-2.835, 0.3, None),
    (0.0, 0.21, (1.51, 64.2)),  # 10
    (0.0, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5682, 1.557e-01, 1.6252e-02, -2.1589e-01, 4.2254e-01, -3.643e-01, 7.304e-02),
    2: (-9.4488, -1.1962e-02, 1.5258e-01, -1.5872e-01, -2.7911e-01, 4.6506e-01, -1.916e-01),
    4: (-16.957, -1.1701e-02, 5.6359e-02, 1.4459e+00, -5.2508e+00, 7.1494e+00, -3.3942e+00),
    5: (1.1619, 6.6095e-02, -4.9373e-01, 5.5707e+00, -1.947e+01, 3.2232e+01, -1.957e+01),
    6: (0.32059, -3.2273e-01, -2.1129e-01, 1.582e+00, -6.9016e+00, 9.9166e+00, -4.2205e+00),
    7: (-18.009, -2.2646e-01, 1.1753e+00, -4.3243e+00, 6.1807e+00, -4.2357e+00, 1.2548e+00),
    8: (0.0085164, 1.2738e+00, -1.5777e+00, 4.8502e-01, 8.6293e-01, -9.0078e-01, 2.8385e-01),
    9: (-1.1926, 4.6532e-01, -7.4545e-01, 5.3366e-01, -2.0739e-01, 3.9e-02, -2.3421e-03),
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
# From surface 9, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
