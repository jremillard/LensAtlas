"""US8432622B2/embodiment-5: miniature camera lens, 4 elements, 2.74 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.74 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.64445, 1.005, (1.53, 55.8)),  # 1
    (1.96715, 3.719, None),
    (0.0, 0.158, None),  # 3: stop
    (-2.81768, 1.2, (1.53, 55.8)),
    (-0.95766, 0.15, None),  # 5
    (4.7826, 0.5, (1.633, 23.4)),
    (1.30832, 0.496, None),
    (-3.7037, 1.456, (1.53, 55.8)),
    (-1.26085, 1.3, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.892, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.60255, -8.00537e-04, -2.47387e-03, 3.21218e-04, -1.21468e-05),
    2: (-0.602771, -7.96201e-03, -6.97705e-03, 1.58009e-03, -1.0821e-04),
    4: (2.05649, -8.32685e-02, -1.10373e-02, -5.48688e-02, 4.6594e-02),
    5: (-2.43994, -1.26999e-01, 5.00147e-02, -3.26737e-02, 1.22631e-02),
    6: (-1.0, -1.60354e-01, 5.36818e-02, 3.86557e-04, -2.6148e-03),
    7: (-5.0652, -6.13151e-02, 2.13206e-02, -5.46537e-03, 3.07192e-05),
    8: (-13.726, 7.72693e-02, -1.8687e-02, 2.06724e-04, 1.57797e-04),
    9: (-0.775465, 3.6648e-02, -6.59755e-03, 3.08948e-03, 0.0),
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
