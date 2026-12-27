"""US9304295B2/embodiment-4: miniature camera lens, 6 elements, 5.44 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.44 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (3.596, 0.39, (1.544, 55.9)),
    (2.988, 0.165, None),
    (2.023, 0.571, (1.544, 55.9)),
    (2.91, 0.275, None),  # 5
    (6.285, 0.934, (1.544, 55.9)),
    (-4.132, 0.43, None),
    (-1.755, 0.916, (1.65, 21.4)),
    (-4.24, 0.192, None),
    (9.557, 0.618, (1.544, 55.9)),  # 10
    (33.522, 0.071, None),
    (2.262, 1.335, (1.535, 56.3)),
    (2.226, 0.85, None),
    (0.0, 0.34, (1.517, 64.2)),
    (0.0, 0.826, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-18.79, 1.8594e-02, 2.4426e-03, -1.2596e-02, 6.3156e-03, -1.5021e-03, 0.0, 0.0),
    3: (-9.7492, -7.946e-02, 7.8694e-02, -6.001e-02, 2.0827e-02, -3.1728e-03, 0.0, 0.0),
    4: (-0.47761, -1.1066e-01, 6.5531e-02, -4.2564e-02, 1.4658e-02, -3.612e-03, 4.1562e-04, 0.0),
    5: (1.362, -5.3175e-02, -1.6776e-05, 5.1202e-03, -6.5293e-03, 1.8418e-03, -1.8454e-04, 0.0),
    6: (2.9695, -3.302e-02, -6.1653e-03, 2.3989e-03, -3.0019e-04, -5.7843e-04, 1.5919e-04, 0.0),
    7: (-1.3516, -3.1695e-02, -5.2363e-03, 3.4703e-03, -9.2183e-04, -1.5279e-05, 3.5184e-05, 0.0),
    8: (-1.6816, -1.9163e-02, 4.0925e-03, 1.0093e-02, -6.9354e-03, 1.7947e-03, -1.6142e-04, 0.0),
    9: (-2.6172, -3.8805e-02, 2.288e-02, -5.7183e-03, 8.8037e-04, -1.0653e-04, 9.8605e-06, 0.0),
    10: (2.4449, 1.9349e-02, -1.297e-02, 2.7589e-03, -3.2392e-04, -1.1633e-05, 3.8872e-06, 0.0),
    11: (3.0, 4.5896e-02, -2.4466e-02, 7.3173e-03, -1.4588e-03, 1.7717e-04, -1.1546e-05, 3.0756e-07),
    12: (-3.9747, -2.5493e-02, 1.3794e-03, 4.0378e-04, -8.4672e-05, 6.8141e-06, -2.1535e-07, 4.8534e-10),
    13: (-1.1249, -4.3561e-02, 7.3996e-03, -1.0572e-03, 1.0855e-04, -7.1199e-06, 2.6111e-07, -4.0631e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
