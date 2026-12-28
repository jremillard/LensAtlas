"""US8736980B2/embodiment-10: wide-angle lens, 5 elements, 1.54 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.54 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.731, 0.581, (1.634, 23.8)),  # 1
    (-59.524, 0.426, None),
    (-1.528, 0.258, (1.535, 56.3)),
    (-1.193, -0.064, None),
    (0.0, 0.094, None),  # 5: stop
    (1.863, 1.052, (1.544, 55.9)),
    (-0.737, 0.188, None),
    (-0.317, 0.23, (1.64, 23.3)),
    (-1.046, 0.041, None),
    (0.52, 0.443, (1.544, 55.9)),  # 10
    (1.2, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, 1.8954e-01, -6.6375e-02, 1.2372e-02, 1.3775e-02, -7.3463e-03, 1.4901e-03, 0.0),
    2: (-20.0, 4.2345e-01, 1.5545e-01, -1.2216e-02, -4.4387e-01, 1.0914e+00, 2.7019e+00, 0.0),
    3: (-11.136, -1.692e-01, -2.35e+00, 9.5345e+00, -3.9678e+01, 3.5927e+01, 9.494e-07, 0.0),
    4: (-5.2209, -7.2327e-01, -2.051e+00, 1.458e+01, -4.6267e+01, 3.7781e+01, 4.113e-08, 0.0),
    6: (-4.3278, -4.9488e-01, 2.3877e+00, -3.2048e+01, 2.0032e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-9.403, -2.7126e+00, 9.1517e+00, -2.3447e+01, 3.5857e+01, -2.9594e+01, 1.0523e+01, 0.0),
    8: (-3.0657, -3.2998e+00, 1.8977e+01, -5.7194e+01, 9.486e+01, -7.9654e+01, 2.5993e+01, 0.0),
    9: (0.045086, -6.9521e-01, 6.7261e+00, -1.5894e+01, 2.085e+01, -1.4694e+01, 4.3976e+00, 0.0),
    10: (-6.7859, 3.3847e-02, -4.5252e-01, 7.8604e-01, -8.0728e-01, 4.7166e-01, -1.4131e-01, 1.6972e-02),
    11: (-0.66939, -2.1912e-01, -2.5706e-01, 6.0389e-01, -6.0628e-01, 3.2565e-01, -9.2184e-02, 1.0795e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
