"""US8305697B1/embodiment-7: miniature camera lens, 5 elements, 3.83 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.83 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.81818, 0.691, (1.514, 56.8)),  # 1
    (14.2857, 0.1, None),
    (20.089, 0.26, (1.633, 23.4)),
    (6.8957, 0.093, None),
    (0.0, 0.473, None),  # 5: stop
    (-6.2943, 0.494, (1.633, 23.4)),
    (15.0217, 0.174, None),
    (-4.4379, 1.083, (1.535, 56.3)),
    (-0.69753, 0.295, None),
    (-5.0297, 0.34, (1.544, 55.9)),  # 10
    (1.0596, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.05016, 1.355e-01, -8.87502e-02, 1.05579e-01, -1.00174e-01, 4.96425e-02, -1.22257e-02),
    2: (-50.0, -2.5326e-02, 2.67905e-02, -1.16821e-01, 1.91158e-01, -1.32973e-01, 3.11196e-02),
    3: (0.00000000000000614514, -4.81189e-02, 3.18494e-02, 1.20602e-01, -2.36084e-01, 3.48739e-01, -2.15547e-01),
    4: (-0.0000000000000000877373, -3.09185e-02, 7.96672e-02, -8.21582e-02, 5.70076e-01, -8.58411e-01, 0.0),
    6: (-50.0, -1.84501e-01, -1.08899e-01, 1.50024e-01, -6.43248e-02, 3.07036e-02, 2.39117e-01),
    7: (-50.0, -9.84058e-02, -3.05175e-02, 6.38183e-02, -3.67541e-02, 9.13283e-03, 1.39438e-02),
    8: (9.60661, -1.17812e-01, 1.56502e-01, -1.52823e-01, 1.34191e-01, -6.47746e-02, 1.81758e-03),
    9: (-2.61801, -1.71828e-01, 1.01823e-01, -6.76835e-02, 3.35572e-02, -9.46845e-03, 0.0),
    10: (-0.903408, 9.20775e-02, -4.93443e-02, 1.01952e-02, -4.59717e-04, -9.30588e-05, 8.5047e-06),
    11: (-8.89204, -1.47062e-02, 3.81662e-03, -3.55635e-03, 9.24582e-04, -9.24875e-05, 2.96692e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
