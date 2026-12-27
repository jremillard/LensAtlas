"""US8891178B2/embodiment-7: miniature camera lens, 4 elements, 7.86 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.86 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (3.9272, 0.671, (1.53, 8.11)),  # 1
    (42.9824, 0.029, None),
    (0.0, 0.686, None),  # 3: stop
    (-1.15585, 0.35, 1.53),
    (-14.6551, 0.262, None),  # 5
    (1.51791, 2.2, 1.53),
    (-2.40375, 0.445, None),
    (-1.85695, 2.2, 1.608),
    (-5.5303, 2.0, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.5, None),
    (0.0, 0.55, 1.51),
    (0.0, 1.746, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10.0, 1.94354e-02, -7.71529e-03, 2.0036e-03, -7.78438e-04, 0.0, 0.0),
    2: (-1.0, 6.11851e-03, -8.06933e-03, 4.73672e-03, -3.40461e-03, 6.07414e-04, 0.0),
    4: (-5.1536, 4.36719e-02, -2.09675e-02, 5.19662e-03, -1.45177e-03, 1.50006e-04, 4.99339e-05),
    5: (-10.0, 6.44087e-02, -2.54729e-02, 5.876e-03, -1.03071e-03, 2.05641e-04, -1.99953e-05),
    6: (-6.7692, 1.20157e-02, -3.79559e-03, 6.409e-04, -1.03255e-04, 0.0, 0.0),
    7: (-4.10448, -1.27502e-02, 5.2458e-03, -1.03416e-03, 4.59849e-05, 0.0, 0.0),
    8: (-2.50093, 6.45199e-03, 1.25111e-03, -4.98841e-04, 5.72713e-05, 0.0, 0.0),
    9: (-1.0, 1.00477e-02, -4.1718e-04, 8.74516e-06, 9.09433e-07, 0.0, 0.0),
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
