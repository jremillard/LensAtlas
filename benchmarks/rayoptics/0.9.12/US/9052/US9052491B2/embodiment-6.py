"""US9052491B2/embodiment-6: miniature camera lens, 5 elements, 5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.569, None),  # 1: stop
    (1.824, 0.88, (1.544, 55.9)),
    (15.801, 0.05, None),
    (9.601, 0.24, (1.64, 23.3)),
    (3.121, 0.461, None),  # 5
    (51.094, 0.59, (1.544, 55.9)),
    (-15.955, 0.801, None),
    (27.356, 0.631, (1.64, 23.3)),
    (8.774, 0.13, None),
    (2.339, 0.916, (1.535, 55.7)),  # 10
    (1.835, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2234, -2.607e-03, -9.355e-03, 2.3699e-02, -3.0566e-02, 1.7446e-02, -4.1308e-03, 0.0),
    3: (-89.999, -1.3946e-01, 2.8721e-01, -3.0892e-01, 1.9273e-01, -6.5902e-02, 9.1372e-03, 0.0),
    4: (-73.511, -2.0683e-01, 4.5958e-01, -5.1513e-01, 3.4658e-01, -1.2642e-01, 1.9521e-02, 0.0),
    5: (-23.381, 3.8118e-04, 1.2991e-01, -1.4404e-01, 1.0978e-01, -4.8835e-02, 1.4492e-02, 0.0),
    6: (-1.0011, -6.9388e-02, 1.6281e-02, -4.8624e-02, 6.5608e-02, -4.5554e-02, 1.3495e-02, 0.0),
    7: (-44.562, -4.7029e-02, 3.0596e-03, -3.57e-02, 6.0347e-02, -4.5285e-02, 1.6965e-02, -2.3989e-03),
    8: (-90.0, 4.4497e-02, -7.3932e-02, 4.5358e-02, -1.9083e-02, 3.8855e-03, -2.8249e-04, 0.0),
    9: (-16.491, -4.0421e-02, 1.8388e-02, -7.417e-03, 7.9377e-04, 6.5298e-05, -1.0991e-05, 0.0),
    10: (-2.2774, -1.9536e-01, 8.2077e-02, -2.3539e-02, 4.5076e-03, -5.1991e-04, 3.2402e-05, -8.3937e-07),
    11: (-1.1897, -1.3139e-01, 4.7759e-02, -1.351e-02, 2.5149e-03, -2.8022e-04, 1.6674e-05, -4.0343e-07),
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
