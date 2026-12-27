"""US10139594B2/embodiment-6: miniature camera lens, 4 elements, 8.41 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.41 / 2.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.798, 1.089, (1.515, 56.5)),  # 1
    (-9.605, -0.28, None),
    (0.0, 0.35, None),  # 3: stop
    (-9.195, 2.7, (1.607, 26.6)),
    (9.753, 1.182, None),  # 5
    (5.445, 0.466, (1.66, 20.4)),
    (5.102, 0.459, None),
    (-2.371, 0.43, (1.544, 55.9)),
    (-3.505, 0.958, None),
    (0.0, 0.3, (1.51, 64.2)),  # 10
    (0.0, 0.989, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2681, 5.9041e-04, 3.0563e-03, -7.5902e-03, 5.8148e-03, -2.6458e-03, 5.5685e-04, -4.834e-05),
    2: (7.2575, -2.7686e-03, -2.8757e-03, 5.5663e-04, -1.2066e-03, 4.8806e-04, -6.5615e-05, 0.0),
    4: (15.714, 7.0079e-03, 2.8595e-04, 7.2772e-04, -1.2254e-03, 6.5938e-04, -9.0533e-05, 0.0),
    5: (26.822, 6.6675e-03, 3.353e-03, 1.1274e-03, -8.2818e-04, 4.0842e-04, 0.0, 0.0),
    6: (-2.6338, -5.5894e-02, 7.2415e-03, -7.6254e-03, 2.133e-03, -6.8344e-04, 1.5651e-04, 0.0),
    7: (4.2232, -7.1609e-02, 1.3664e-02, -6.147e-03, 1.2629e-03, -9.2164e-05, 4.6431e-06, 0.0),
    8: (-0.52139, -2.1907e-02, 2.9287e-02, -2.8888e-03, -1.8073e-03, 5.906e-04, -6.0488e-05, 1.7487e-06),
    9: (-0.31495, -7.9344e-03, 1.6792e-02, -4.0898e-03, 2.6185e-04, 6.549e-05, -2.0311e-05, 2.0687e-06),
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
