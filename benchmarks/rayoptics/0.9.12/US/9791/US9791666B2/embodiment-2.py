"""US9791666B2/embodiment-2: miniature camera lens, 4 elements, 3.51 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.51 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.398, 0.813, (1.53, 55.8)),  # 1
    (-3.568, -0.047, None),
    (0.0, 0.129, None),  # 3: stop
    (-4.665, 0.85, (1.661, 20.4)),
    (8.525, 0.563, None),  # 5
    (-20.111, 0.413, (1.661, 20.4)),
    (-27.39, 0.182, None),
    (-2.009, 0.28, (1.544, 55.9)),
    (-75.682, 0.3, None),
    (0.0, 0.1, (1.517, 64.2)),  # 10
    (0.0, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.7056, 9.3732e-02, -9.5139e-02, 2.2981e-01, -6.5664e-01, 8.2958e-01, -4.3758e-01),
    2: (14.07, 1.263e-01, -2.2282e+00, 1.69e+01, -6.3639e+01, 1.1801e+02, -8.5044e+01),
    4: (11.603, 4.1519e-02, -7.9395e-01, 6.9e+00, -2.6885e+01, 5.1295e+01, -3.7711e+01),
    5: (-22.115, -3.3952e-02, 5.2885e-02, 3.1853e-02, -9.0983e-02, 3.0947e-02, 5.6204e-01),
    6: (50.0, -4.3708e-01, 2.3043e-01, -4.1803e+00, 1.4933e+01, -2.9411e+01, 2.2608e+01),
    7: (44.313, -2.467e-01, 2.0865e-01, -1.838e+00, 4.8926e+00, -5.4362e+00, 2.2789e+00),
    8: (-2.6612, -2.2959e-01, 1.9465e-01, -7.0578e-01, 2.4729e+00, -2.9474e+00, 1.1273e+00),
    9: (-1.0, -1.9906e-01, -1.3209e-01, 6.9158e-01, -9.3177e-01, 5.7729e-01, -1.4861e-01),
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
