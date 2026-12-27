"""US8891178B2/embodiment-9: miniature camera lens, 4 elements, 4.83 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.83 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (67.2948, 0.498, (1.507, 15.69)),  # 1
    (-9.0071, 0.15, None),
    (0.0, 0.266, None),  # 3: stop
    (-1.57646, 1.168, 1.537),
    (-7.5097, 0.15, None),  # 5
    (1.75136, 2.388, 1.537),
    (-1.98104, 0.351, None),
    (-1.01121, 1.03, 1.622),
    (-2.01376, 2.0, None),
    (0.0, 0.55, 1.51),  # 10
    (0.0, 1.424, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10.0, 6.19246e-02, 1.08579e-02, -1.18517e-02, 6.65404e-03, 0.0, 0.0),
    2: (-10.0, 1.2911e-01, -1.69671e-02, 1.34437e-02, -2.35857e-03, 0.0, 0.0),
    4: (-3.24237, 7.12407e-02, -1.15906e-01, 8.80044e-02, -5.36583e-02, 1.22686e-02, -2.95524e-03),
    5: (-1.05262, -1.47859e-02, -2.52212e-02, 9.54154e-03, -2.23788e-03, 8.09643e-05, -2.0931e-05),
    6: (-2.66297, -7.33198e-03, 5.43922e-03, -1.46754e-03, 7.24853e-05, 0.0, 0.0),
    7: (-3.91057, 8.36212e-03, 2.31378e-03, -8.58323e-04, 7.08339e-05, 0.0, 0.0),
    8: (-1.85849, 3.44626e-02, -1.92032e-03, 3.34966e-04, -1.99488e-05, 0.0, 0.0),
    9: (-2.23851, 2.86259e-02, 1.61385e-03, 2.92661e-05, -2.10776e-05, 0.0, 0.0),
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
