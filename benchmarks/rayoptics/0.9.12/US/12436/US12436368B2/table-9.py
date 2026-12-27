"""US12436368B2/table-9: miniature camera lens, 7 elements, 1.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.848, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.286, None),
    (-7.303, 0.8, (1.539, 56)),
    (3.7, 0.786, None),
    (15.919, 1.084, (1.669, 20.4)),  # 5
    (-13.106, 0.827, None),
    (0.0, 0.313, None),  # 7: stop
    (-9.392, 1.817, (1.528, 52.2)),
    (-3.0, 0.11, None),
    (4.133, 2.074, (1.537, 56.1)),  # 10
    (-4.804, 0.18, None),
    (-5.251, 0.8, (1.668, 20.4)),
    (4.476, 0.11, None),
    (4.348, 2.332, (1.539, 56)),
    (-5.209, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.78, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.882e-02, -2.311e-03, 1.443e-04, -3.196e-06),
    4: (0.0, 2.307e-02, 1.675e-03, 1.124e-03, -4.025e-04),
    5: (0.0, 1.217e-03, 4.528e-03, -6.745e-04, -2.125e-04),
    6: (0.0, 1.343e-02, 3.248e-03, -1.251e-03, -1.488e-05),
    8: (0.0, 1.477e-02, -2.914e-03, 3.216e-04, -2.271e-04),
    9: (0.0, -7.219e-04, 1.251e-03, -3.916e-04, 0.0),
    10: (0.0, -7.446e-03, 1.807e-03, -3.336e-04, 2.8e-05),
    11: (0.0, -1.832e-02, 1.166e-02, -2.431e-03, 1.633e-04),
    12: (0.0, -1.232e-02, 8.755e-03, -2.173e-03, 1.351e-04),
    13: (0.0, 4.881e-03, -1.696e-03, 7.696e-05, -1.52e-06),
    14: (-0.5563, -4.831e-04, -7.304e-05, -1.818e-05, 2.392e-07),
    15: (-7.701, -4.035e-03, 9.157e-04, -7.547e-05, 1.413e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
