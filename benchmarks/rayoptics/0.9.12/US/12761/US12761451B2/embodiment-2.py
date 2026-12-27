"""US12761451B2/embodiment-2: wide-angle lens, 6 elements, 1.62 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.62 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.3025, 0.345, (1.511, 56.8)),  # 1
    (0.8933, 0.872, None),
    (0.0, -0.175, None),
    (2.3818, 0.992, (1.642, 22.5)),
    (6.1128, 0.063, None),  # 5
    (0.0, 0.042, None),  # 6: stop
    (-35.5661, 0.866, (1.511, 56.8)),
    (-100.0, 0.04, None),
    (0.0, 0.031, None),
    (1.8491, 1.146, (1.518, 58.9)),  # 10
    (-2.3871, 0.065, None),
    (-0.9132, 0.446, (1.697, 16.3)),
    (-1.6332, 0.03, None),
    (1.2013, 1.331, (1.544, 56)),
    (3.4946, 0.3, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.07158, -1.8779868e-02, -2.1803455e-03, 1.8669603e-03, -2.0627705e-04, 0.0, 0.0, 0.0),
    2: (-0.962115, -5.6504184e-02, 3.9294021e-02, -1.7036441e-01, 1.2560102e-01, -2.7320381e-02, 0.0, 0.0),
    4: (-5.30801, 3.5583707e-02, -1.5780094e-02, -6.5709793e-02, 9.9696507e-02, -3.6264714e-02, 0.0, 0.0),
    5: (-74.2363, 1.9211748e-01, 1.4288712e-01, 5.941472e-01, -2.5720847e+00, 9.7058084e+00, 0.0, 0.0),
    7: (-87.8911, 1.872446e-01, -8.4419042e-01, 8.4882473e+00, -3.5350149e+01, 7.8946831e+01, -6.9065083e+01, 0.0),
    8: (5.0, -8.4321355e-01, 2.6857155e+00, -5.5110044e+00, 6.7511053e+00, -4.7023035e+00, 1.5264981e+00, 0.0),
    10: (-32.2314, -2.8023548e-01, 8.2079439e-01, -1.1055832e+00, 7.8203664e-01, -2.7219436e-01, 3.7974274e-02, 0.0),
    11: (-4.83943, -1.4133905e-01, -2.5223899e-01, 8.4916884e-01, -1.0580988e+00, 6.8365712e-01, -2.3222745e-01, 3.4566759e-02),
    12: (-0.82273, 8.5734157e-01, -1.4418577e+00, 1.9591056e+00, -1.8232369e+00, 9.8305072e-01, -2.6412096e-01, 2.5997228e-02),
    13: (-0.443422, 4.013224e-01, -3.534156e-01, 2.6081583e-01, -1.7145155e-01, 7.6347011e-02, -1.7755555e-02, 1.6062881e-03),
    14: (-0.986611, -2.0001261e-01, 8.0573244e-02, -1.894732e-02, -3.2169422e-03, 2.5709781e-03, -4.5243008e-04, 2.6157207e-05),
    15: (-2.48599, -4.7216252e-02, 1.6903702e-02, -2.7894334e-03, -1.6871224e-04, 1.2503161e-04, -1.7285847e-05, 8.2712986e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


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
