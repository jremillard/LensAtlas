"""US8891178B2/embodiment-2: miniature camera lens, 4 elements, 5.74 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.74 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (7.5008, 2.369, 1.524),  # 1
    (2.63081, 1.041, None),
    (0.0, 0.161, None),  # 3: stop
    (-3.6081, 1.69, 1.524),
    (-5.1759, 0.1, None),  # 5
    (2.55317, 2.5, (1.524, 2.75)),
    (-2.1856, 0.244, None),
    (-1.59324, 1.062, 1.616),
    (-3.9953, 2.0, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.5, None),
    (0.0, 0.55, 1.51),
    (0.0, 2.451, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.05593, 8.69184e-03, -4.42007e-04, 2.57541e-05, -2.64866e-06, 0.0, 0.0),
    2: (-6.42055, 9.32657e-02, -5.64444e-03, 6.79312e-03, -2.951e-04, 0.0, 0.0),
    4: (-0.675502, 4.97678e-02, -1.99467e-02, 1.94802e-02, -2.05296e-02, 1.22684e-02, -2.95526e-03),
    5: (-7.85324, -1.76382e-02, -3.45383e-03, 1.9018e-03, -1.0758e-03, 2.81804e-04, -3.06855e-05),
    6: (-1.33578, -1.73398e-02, 2.71893e-03, -6.60107e-04, 3.91233e-05, 0.0, 0.0),
    7: (-2.68525, -1.82812e-03, 1.46483e-03, -5.47915e-04, 5.14116e-05, 0.0, 0.0),
    8: (-1.97141, 2.77164e-02, -3.7385e-03, 1.1187e-04, 2.67559e-05, -1.44567e-06, 0.0),
    9: (-7.61229, 2.02439e-02, 6.02738e-04, -4.77163e-04, 1.5265e-05, 1.9091e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 4: 8}  # number: front surface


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
