"""US9678304B2/embodiment-3: miniature camera lens, 5 elements, 3.036 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.036 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.40014, 0.562481, (1.565, 54.5)),  # 1
    (5.32312, 0.221589, None),
    (0.0, 0.141937, None),  # 3: stop
    (-12.7185, 0.358291, (1.565, 58)),
    (-16.5654, 0.081648, None),  # 5
    (7.58038, 0.459422, (1.565, 58)),
    (-6.64867, 0.252933, None),
    (-2.13045, 1.468495, (1.565, 58)),
    (-1.0182, 0.05, None),
    (1.80054, 0.599696, (1.65, 21.4)),  # 10
    (0.77866, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.244325, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.36482, 2.65527e-02, 1.10284e-02, -1.27974e-02, 1.37988e-02, -7.74845e-03, 1.72982e-03),
    2: (15.179105, 1.13101e-02, -7.20601e-02, 1.47217e-01, -1.8338e-01, 1.10288e-01, -2.58269e-02),
    4: (16.097283, -6.78117e-02, 5.63931e-02, -1.23412e-01, 7.7054e-02, 3.26118e-03, -3.95173e-02),
    5: (50.0, -1.63537e-01, -5.82329e-02, 1.71924e-01, -1.66822e-01, 5.07795e-02, -1.42915e-02),
    6: (-37.909533, -1.56886e-01, -3.8479e-02, -5.36489e-02, 2.66998e-02, 9.36045e-02, -1.10559e-01),
    7: (-50.0, -3.9527e-02, -5.71718e-02, -4.97798e-02, 3.59219e-02, 8.30722e-03, -1.11254e-02),
    8: (1.009196, 2.74683e-02, -2.67515e-02, -5.60811e-02, 2.03401e-02, 1.87968e-02, -7.45733e-03),
    9: (-2.043093, -1.63499e-02, -1.16028e-02, -1.65105e-03, 1.04787e-03, 1.25096e-06, -1.8857e-05),
    10: (-16.638579, -1.64322e-02, -1.07344e-02, 3.14226e-03, -4.3357e-04, 2.32629e-05, 2.27622e-07),
    11: (-4.214804, -3.1238e-02, 5.64735e-03, -6.93053e-04, 2.18584e-05, 2.03029e-06, -1.19686e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
