"""US9383556B2/embodiment-6: miniature camera lens, 4 elements, 5.57 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.57 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.374, None),  # 1: stop
    (1.776, 0.892, (1.535, 62.9)),
    (7.708, 0.698, None),
    (-1.729, 0.536, (1.619, 23.5)),
    (-1.946, 0.337, None),  # 5
    (-1.675, 0.608, (1.569, 30.2)),
    (-1.516, 1.11, None),
    (-2.518, 0.4, (1.523, 55.8)),
    (-14.639, 0.6, None),
    (0.0, 0.1, (1.506, 56.8)),  # 10
    (0.0, 0.829, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.62631, 1.9453e-02, -1.272e-02, 3.8693e-02, -4.2778e-02, 2.4561e-02, -6.2831e-03, 0.0),
    3: (-19.971, 5.6481e-03, -2.5559e-02, 2.9807e-02, -2.2725e-02, 4.391e-04, 0.0, 0.0),
    4: (-0.76679, -4.6694e-03, 4.354e-02, -1.2582e-01, 1.3687e-01, -5.8581e-02, 1.062e-02, 0.0),
    5: (-13.88, -1.4801e-01, 3.0495e-01, -3.3256e-01, 2.0962e-01, -6.8779e-02, 0.0, 0.0),
    6: (0.15936, 9.986e-02, -2.583e-02, 6.5435e-02, -7.9912e-02, 3.0144e-02, -2.3233e-03, -1.1362e-03),
    7: (-7.8955, -1.7976e-01, 2.0609e-01, -1.5744e-01, 9.2161e-02, -4.0336e-02, 1.0528e-02, 0.0),
    8: (-0.95582, 3.7947e-02, -3.4194e-03, -1.6448e-03, 1.9802e-04, 3.52e-05, -4.1954e-06, 1.1049e-06),
    9: (-1.8763, -3.694e-03, 2.9676e-03, -1.6018e-03, -3.933e-05, 1.0239e-04, -1.8533e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
