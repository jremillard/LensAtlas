"""US12271053B2/embodiment-8: wide-angle lens, 4 elements, 2.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.2 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.5954, 0.58, (1.787, 46.6)),  # 1
    (2.0216, 2.728, None),
    (2.9007, 1.401, (1.787, 46.6)),
    (-7.9635, -0.025, None),
    (0.0, 0.95, None),  # 5: stop
    (-1.7552, 0.665, (1.656, 18.4)),
    (-1.8451, 0.05, None),
    (26.9078, 0.84, (1.535, 56)),
    (-9.7549, 1.6, None),
    (0.0, 0.7, (1.508, 64.2)),  # 10
    (0.0, 0.761, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (-2.59856, -7.63731212e-02, 6.09989301e-02, -4.54557226e-02, 3.90851343e-02, -1.98134777e-02, 3.7810017e-03),
    7: (-6.6399, -8.51766656e-02, 8.71194723e-02, -5.19451163e-02, 2.33042651e-02, -5.16090193e-03, 3.70382691e-04),
    8: (71.6119, 2.58540331e-02, -1.04011207e-02, 1.15327143e-03, 5.62397456e-04, -1.23625709e-04, 6.00818009e-06),
    9: (19.9643, -7.91180393e-03, 2.32183972e-03, 1.35155186e-03, -9.73310465e-04, 2.61052461e-04, -1.84744197e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
