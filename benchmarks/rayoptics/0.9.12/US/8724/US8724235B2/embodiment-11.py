"""US8724235B2/embodiment-11: miniature camera lens, 3 elements, 2.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.016, None),  # 1: stop
    (1.46006, 0.411, (1.544, 55.9)),
    (-1.7071, 0.404, None),
    (-0.43512, 0.281, (1.64, 23.3)),
    (-0.61359, 0.035, None),  # 5
    (2.98653, 0.864, (1.535, 56.3)),
    (2.36934, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-13.1201, 1.08672e-01, -3.365e+00, 1.08331e+01, -4.89049e+01, 5.88533e+00, -3.67348e+01, -2.02297e+01),
    3: (-1.65112, -8.26106e-01, -5.89047e-01, 4.22252e-01, -2.69764e+00, 3.3589e+00, -6.39001e+01, -5.30938e+01),
    4: (-2.5175, -1.58101e+00, 6.9852e+00, 3.215e+01, -1.9136e+02, 2.36149e+02, 8.22089e+01, -2.64909e+01),
    5: (-1.63797, 1.00491e-01, 5.18455e-01, 1.06872e+01, 2.03154e+01, -1.72414e+02, 2.38896e+02, -6.21334e+01),
    6: (2.33802, -6.16755e-01, 1.01421e+00, -8.8215e-01, 4.27718e-01, -8.5262e-02, -2.44353e-01, 2.53656e-01),
    7: (0.258739, -4.26777e-01, 3.2388e-01, -2.32555e-01, 7.99073e-02, -2.84383e-04, -5.99783e-03, -7.84183e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
