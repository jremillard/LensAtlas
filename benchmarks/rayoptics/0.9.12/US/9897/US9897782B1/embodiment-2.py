"""US9897782B1/embodiment-2: wide-angle lens, 6 elements, 1.928 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 6
EPD = 1.928 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (3.568, 0.983, (1.535, 56)),
    (1.132, 1.434, None),
    (12.058, 1.409, (1.635, 23.9)),
    (-22.558, 0.24, None),  # 5
    (0.0, 0.049, None),  # 6: stop
    (2.005, 0.957, (1.535, 56)),
    (-1.724, 0.048, None),
    (-8.844, 0.49, (1.635, 23.9)),
    (1.723, 0.105, None),  # 10
    (3.217, 1.236, (1.535, 56)),
    (-1.804, 0.138, None),
    (6.8, 0.921, (1.635, 23.9)),
    (1.786, 0.645, None),
    (0.0, 0.21, (1.517, 64.167)),  # 15
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4.0623, 2.5439e-03, 2.8125e-04, -1.8449e-06, -4.4109e-07),
    3: (-0.80139, 5.3151e-03, 6.4455e-03, 6.1803e-04, 2.5085e-04),
    4: (-100.15, -2.4552e-02, -9.2819e-03, 4.8989e-03, -4.5972e-04),
    5: (265.9, -8.2677e-02, 5.132e-02, -9.4382e-03, 7.7741e-04),
    7: (-5.7989, -1.0647e-02, 1.4142e-02, -4.9346e-02, 4.8541e-03),
    8: (0.45497, 5.1408e-02, -6.5644e-02, 1.4055e-02, 1.4406e-03),
    9: (57.1, -1.1581e-01, 9.5436e-02, -1.0448e-01, 5.9154e-02),
    10: (-9.4631, 2.0528e-02, 5.6325e-03, -1.7329e-03, 3.5443e-04),
    11: (-0.59344, -6.303e-03, 1.0963e-02, -2.4302e-03, 6.4237e-04),
    12: (-2.9769, 1.395e-02, -4.4542e-04, -8.2348e-03, 4.1158e-03),
    13: (-101.45, -4.4379e-02, -1.6166e-02, 3.6676e-03, -1.5911e-03),
    14: (-6.8808, -4.1112e-02, 4.9707e-03, -8.2197e-04, 4.0465e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
