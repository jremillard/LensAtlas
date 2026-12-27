"""US8891178B2/embodiment-8: miniature camera lens, 4 elements, 6.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.95 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (6.7563, 1.502, (1.507, 33.08)),  # 1
    (10.4615, 1.782, None),
    (0.0, 0.282, None),  # 3: stop
    (-2.55687, 2.2, 1.507),
    (-6.9598, 0.094, None),  # 5
    (2.80321, 2.5, 1.511),
    (-1.6188, 0.184, None),
    (-1.2725, 1.915, 1.571),
    (-4.4928, 2.0, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.51),
    (0.0, 2.004, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.33581, 1.21569e-02, -1.45133e-04, 6.01263e-05, -1.86198e-07, 0.0, 0.0),
    2: (-99.0, 3.20996e-02, -3.966e-03, 1.68541e-03, -2.08963e-04, 0.0, 0.0),
    4: (-0.243506, 3.81453e-02, -1.78805e-02, 1.5896e-02, -1.77168e-02, 1.13271e-02, -3.02677e-03),
    5: (-0.540645, -1.21312e-02, -8.53043e-04, -3.77406e-04, 7.07523e-05, 7.58292e-07, -1.824e-06),
    6: (-1.43108, -1.78945e-02, 2.6631e-03, -8.89249e-04, 6.82978e-05, 0.0, 0.0),
    7: (-2.30531, 2.37627e-03, 1.92826e-03, -8.43278e-04, 9.61616e-05, 0.0, 0.0),
    8: (-1.71526, 2.44983e-02, -3.51763e-03, 2.65369e-04, 7.67337e-06, 0.0, 0.0),
    9: (-6.73273, 7.68624e-03, 3.34691e-04, -2.21632e-04, 1.29792e-05, 0.0, 0.0),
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
