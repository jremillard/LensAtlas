"""US9341815B1/embodiment-7: miniature camera lens, 3 elements, 2.36 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.36 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.51, 0.85, (1.57, 30.2)),  # 1
    (-5.516, 0.02, None),
    (0.0, 0.391, None),  # 3: stop
    (-0.885, 0.408, (1.57, 30.2)),
    (-0.497, 0.035, None),  # 5
    (29.27, 0.3, (1.57, 30.2)),
    (0.719, 0.4, None),
    (0.0, 0.21, (1.511, 64.2)),
    (0.0, 0.468, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.3078, -9.8572e-02, 5.1387e-02, -2.6114e-01, 8.8374e-02, 0.0, 0.0, 0.0),
    2: (2.8399, -1.5837e-01, -1.1279e+00, 7.0505e+00, -1.3679e+01, 0.0, 0.0, 0.0),
    4: (-3.2032, -6.9751e-01, -5.4653e+00, 7.3725e+01, -3.6506e+02, 1.1721e+03, -1.7678e+03, 0.0),
    5: (-5.5086, -4.5776e+00, 3.6716e+01, -1.8716e+02, 5.7319e+02, -8.6214e+02, 4.8177e+02, 0.0),
    6: (90.0, -3.4541e+00, 2.6975e+01, -1.3154e+02, 3.9706e+02, -7.0866e+02, 6.8456e+02, -2.7542e+02),
    7: (-12.226, -9.7885e-01, 2.9724e+00, -6.529e+00, 8.0341e+00, -4.2567e+00, -4.864e-01, 9.7757e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
