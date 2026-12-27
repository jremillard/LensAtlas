"""US10545315B2/embodiment-5: camera lens, 5 elements, 10.63 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.63 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.822, None),  # 1: stop
    (2.777, 1.46, (1.545, 56.1)),
    (-56.414, 0.163, None),
    (-12.212, 0.35, (1.65, 21.5)),
    (6.857, 1.104, None),  # 5
    (7.505, 1.147, (1.661, 20.3)),
    (-8.063, 0.152, None),
    (-4.297, 0.35, (1.65, 21.5)),
    (-29.279, 1.368, None),
    (-2.945, 0.353, (1.544, 56)),  # 10
    (-6.183, 0.2, None),
    (0.0, 1.21, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.67, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10085, -1.6373e-03, -2.5578e-04, 2.1467e-04, -2.1877e-04, 6.71e-05, -7.9093e-06, 0.0),
    3: (-88.285, 1.5529e-02, -1.4081e-02, 5.6798e-03, -9.1757e-04, -3.0022e-05, 1.4775e-05, 0.0),
    4: (18.008, 4.9104e-02, -3.4273e-02, 1.5477e-02, -3.4125e-03, 1.9087e-04, 2.2587e-05, 0.0),
    5: (-12.653, 4.4573e-02, -1.88e-02, 4.5619e-03, 2.2085e-03, -1.598e-03, 2.5802e-04, 0.0),
    6: (-12.999, -1.269e-02, -2.0317e-03, -4.7841e-03, 4.4446e-03, -1.7841e-03, 2.4215e-04, 0.0),
    7: (-14.014, -4.7043e-02, -8.2687e-03, 2.2468e-02, -1.273e-02, 3.1254e-03, -2.932e-04, 0.0),
    8: (-35.382, 4.8117e-02, 5.0751e-03, -5.2636e-02, 6.4163e-02, -3.7305e-02, 1.07e-02, -1.2133e-03),
    9: (40.736, 1.4355e-01, -6.7256e-03, -7.5732e-02, 9.4516e-02, -5.8658e-02, 1.8878e-02, -2.4621e-03),
    10: (1.309, 1.8383e-02, -6.5361e-03, -8.159e-03, 9.8842e-03, -4.9333e-03, 1.204e-03, -1.2283e-04),
    11: (9.6966, 3.7337e-03, -1.1946e-02, 5.7353e-03, -2.8746e-03, 1.1103e-03, -2.5463e-04, 2.3203e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
