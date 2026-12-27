"""US8891178B2/embodiment-5: miniature camera lens, 4 elements, 4.89 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.89 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (67.2948, 0.493, (1.537, 13.68)),  # 1
    (-8.2323, 0.15, None),
    (0.0, 0.279, None),  # 3: stop
    (-1.57954, 1.199, 1.537),
    (-11.4499, 0.15, None),  # 5
    (1.67947, 2.489, 1.537),
    (-1.83703, 0.337, None),
    (-0.95864, 0.903, 1.622),
    (-1.9566, 2.0, None),
    (0.0, 0.55, 1.51),  # 10
    (0.0, 1.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 5.79512e-02, 8.74987e-03, -1.01548e-02, 5.37865e-03, 0.0, 0.0),
    2: (-10.0, 1.255e-01, -2.21545e-02, 1.38117e-02, -1.51698e-03, 0.0, 0.0),
    4: (-3.63508, 7.53775e-02, -1.16018e-01, 8.56097e-02, -4.77544e-02, 1.22686e-02, -2.95524e-03),
    5: (-7.70917, -1.33309e-02, -2.5686e-02, 9.41193e-03, -1.91802e-03, 8.09642e-05, -2.0931e-05),
    6: (-2.58719, -7.68805e-03, 5.48246e-03, -1.42556e-03, 7.84866e-05, 0.0, 0.0),
    7: (-3.66408, 1.07487e-02, 2.44175e-03, -8.92276e-04, 7.64393e-05, 0.0, 0.0),
    8: (-2.01196, 3.29011e-02, -1.90408e-03, 3.73289e-04, -2.39258e-05, 0.0, 0.0),
    9: (-3.12498, 2.75782e-02, 1.37459e-03, 2.47918e-05, -2.37401e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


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
        sm.add_surface(
            [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
        )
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
