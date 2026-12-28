"""US8345358B2/embodiment-8: miniature camera lens, 5 elements, 4.86 mm, f/2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.86 / 2.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.7086, 0.5, (1.544, 55.9)),  # 1
    (1.41788, 1.462, None),
    (4.7016, 2.62, (1.634, 23.8)),
    (11.2616, 0.106, None),
    (0.0, -0.005, None),  # 5: stop
    (7.1084, 2.8, (1.535, 56.3)),
    (-2.6949, -0.331, None),
    (0.0, 0.431, None),
    (-3.1687, 0.311, (1.65, 21.4)),
    (-33.3333, 1.571, None),  # 10
    (14.3309, 2.628, (1.544, 55.9)),
    (-4.8949, 4.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 3.132, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.44609, -8.28025e-03, 4.52513e-04, -1.17873e-05, 0.0, 0.0),
    2: (-0.798147, -7.46351e-04, -1.33111e-03, 9.57534e-05, 2.42391e-05, -1.32131e-07),
    3: (2.5692, -5.04799e-04, -4.36487e-04, 1.8828e-04, -2.01837e-05, 0.0),
    4: (-13.7213, -1.63217e-02, 4.3437e-03, 3.33208e-03, -9.92868e-04, -2.24496e-11),
    6: (-83.9368, 4.89906e-03, -6.17631e-03, 7.36202e-03, -1.71591e-03, -2.24698e-11),
    7: (-5.24268, 9.007e-03, -1.06589e-02, 1.04105e-03, -6.59139e-05, -1.15313e-06),
    9: (-9.39193, 8.56411e-03, -1.39125e-02, 1.77615e-03, -2.11608e-04, -2.3193e-11),
    10: (-98.459, 8.76857e-03, -7.41694e-03, 1.77298e-03, -2.23783e-04, 1.3174e-05),
    11: (-40.3579, 1.84151e-03, -2.00081e-05, 2.07772e-05, -7.94085e-07, 0.0),
    12: (-2.80514, -4.39996e-04, 1.4196e-04, -2.79232e-06, 1.06458e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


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
