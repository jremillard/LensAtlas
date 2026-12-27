"""US8358473B2/table-7: miniature camera lens, 4 elements, 3.38 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.38 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.32589, 0.461, (1.544, 55.9)),  # 1
    (14.275, 0.05, None),
    (0.0, 0.02, None),  # 3: stop
    (2.41398, 0.23, (1.65, 21.4)),
    (1.26524, 0.544, None),  # 5
    (-2.26485, 0.512, (1.544, 55.9)),
    (-1.92279, 0.521, None),
    (1.26151, 0.632, (1.535, 56.3)),
    (1.1187, 0.6, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.0106828, 2.23769e-02, 2.27375e-02, 4.35646e-02, -1.56208e-02, 0.0, 0.0),
    2: (-34.0769, -3.48808e-02, 2.72496e-01, -5.4938e-01, 3.64034e-01, 0.0, 0.0),
    4: (-32.6928, 7.72565e-02, -2.22905e-01, 3.81232e-01, -7.20717e-01, 0.0, 0.0),
    5: (1.63897, -2.52437e-01, 2.24639e-01, -6.89445e-01, 7.42416e-01, -1.27804e+00, 0.0),
    6: (-2.35841, -2.63179e-01, 1.39406e-01, -3.3401e-01, 1.82712e-01, 4.12067e-01, 0.0),
    7: (-0.0358077, -4.06146e-01, 4.78663e-01, -5.43624e-01, 2.62151e-01, 0.0, 0.0),
    8: (-5.00438, -2.37944e-01, 1.08376e-01, -2.13673e-02, 2.89959e-04, 6.69087e-04, -8.17958e-05),
    9: (-3.97936, -1.50752e-01, 6.63485e-02, -2.53286e-02, 6.39604e-03, -1.00129e-03, 7.79899e-05),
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
