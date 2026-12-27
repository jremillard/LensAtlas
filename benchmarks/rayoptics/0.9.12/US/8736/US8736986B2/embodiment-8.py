"""US8736986B2/embodiment-8: miniature camera lens, 2 elements, 2.7 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.7 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.805, 0.563, (1.53, 55.8)),  # 1
    (-58.864, 0.1, None),
    (0.0, 0.761, None),  # 3: stop
    (2.812, 0.905, (1.583, 30.2)),
    (3.586, 0.3, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.609, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.1011, -1.7076e-02, -1.465e-01, -2.4094e-01, 7.3965e-01, -1.3943e+00, 7.0426e-01, 0.0),
    2: (-100.0, -1.7508e-01, -2.2063e-01, -2.084e-01, 1.7471e+00, -1.3939e+00, -9.6263e-06, 0.0),
    4: (3.8977, -2.0375e-01, 1.3417e-01, -1.3686e+00, 3.1317e+00, -3.0519e+00, 2.0465e-01, 0.0),
    5: (1.4084, 7.0549e-03, -1.5977e-01, 1.0028e-01, -4.8945e-02, 1.6473e-02, -7.8777e-03, 1.6093e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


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
