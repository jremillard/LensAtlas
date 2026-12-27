"""US9995908B2/embodiment-5: miniature camera lens, 4 elements, 3.34 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.34 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.201, None),  # 1: stop
    (1.527, 0.74, (1.518, 63.5)),
    (18.546, 0.391, None),
    (-2.318, 0.321, (1.671, 19.5)),
    (0.0, 0.178, None),  # 5
    (1.941, 0.474, (1.559, 40.4)),
    (-24.033, 0.496, None),
    (1.802, 0.487, (1.534, 55.9)),
    (1.06, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3083, -1.9923e-02, 3.7249e-01, -1.552e+00, 3.0641e+00, -3.0551e+00, 1.1559e+00, 0.0),
    3: (-90.0, -1.4658e-01, 2.6546e-01, -1.2529e+00, 2.2012e+00, -1.8188e+00, 5.6725e-01, 0.0),
    4: (-39.648, -7.7968e-01, 1.5653e+00, -3.2015e+00, 5.3399e+00, -4.4747e+00, 1.4006e+00, 0.0),
    5: (0.0, -5.0746e-01, 3.6296e-01, 6.1118e-01, -1.515e+00, 1.6395e+00, -6.4596e-01, 0.0),
    6: (-6.647, -9.014e-02, -2.5773e-01, 5.9348e-01, -5.893e-01, 3.1511e-01, -8.9499e-02, 1.0701e-02),
    7: (-90.0, 1.081e-01, -3.7194e-01, 4.5725e-01, -2.9282e-01, 1.0528e-01, -2.0374e-02, 1.6402e-03),
    8: (-1.6941, -3.5259e-01, 2.0333e-02, 1.0704e-01, -5.6292e-02, 1.293e-02, -1.4522e-03, 6.4737e-05),
    9: (-3.256, -2.0605e-01, 8.8284e-02, -2.3042e-02, 2.6756e-03, 1.3946e-04, -6.135e-05, 3.8925e-06),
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
