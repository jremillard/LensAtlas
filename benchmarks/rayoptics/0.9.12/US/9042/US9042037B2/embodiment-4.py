"""US9042037B2/embodiment-4: miniature camera lens, 4 elements, 2.62 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.62 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.139, None),  # 1: stop
    (1.579, 0.594, (1.535, 55.7)),
    (-87.225, 0.345, None),
    (48.682, 0.332, (1.65, 21.4)),
    (-113.842, 0.114, None),  # 5
    (-1.573, 0.497, (1.535, 55.7)),
    (-1.637, 0.177, None),
    (1.042, 0.591, (1.491, 58)),
    (0.723, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.1647, 4.44e-02, -1.0557e-01, -4.7e-01, 1.016e+00, -1.5809e+00, -2.3208e-01, -2.8356e-01),
    3: (99.0, -2.7784e-01, -2.6018e-01, 1.338e-01, 2.415e-02, -3.9197e-01, 7.3838e-01, -8.7603e-01),
    4: (-99.0, -3.5431e-01, -6.1304e-01, -1.0798e+00, 7.4137e+00, -7.1238e+00, -9.5857e-01, 2.7269e+00),
    5: (-99.0, 7.0012e-01, -2.3718e+00, 2.1403e+00, 4.4418e-01, -7.6258e-01, -1.7961e-02, -3.1854e-02),
    6: (-22.148, 1.0446e+00, -2.3913e+00, 2.8173e+00, -4.4574e+00, 7.1897e+00, -5.6183e+00, 1.5749e+00),
    7: (-0.65327, -2.376e-02, -8.2415e-02, 2.5864e-01, 3.1756e-01, -1.9282e+00, 2.335e+00, -8.4385e-01),
    8: (-7.5498, -2.5758e-01, -9.1405e-01, 2.2069e+00, -2.8255e+00, 2.2195e+00, -9.2349e-01, 1.5351e-01),
    9: (-1.7858, -5.5751e-01, 5.6409e-01, -4.13e-01, 2.0421e-01, -6.4744e-02, 1.1761e-02, -9.3059e-04),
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
