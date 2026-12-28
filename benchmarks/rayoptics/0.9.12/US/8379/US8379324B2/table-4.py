"""US8379324B2/table-4: miniature camera lens, 5 elements, 4.16 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.16 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.74358, 0.651, (1.544, 55.9)),  # 1
    (-15.5037, 0.024, None),
    (0.0, 0.07, None),  # 3: stop
    (-19.0114, 0.264, (1.634, 23.8)),
    (5.9584, 0.528, None),  # 5
    (-2.61662, 0.347, (1.634, 23.8)),
    (-14.6948, 0.292, None),
    (7.241, 1.062, (1.544, 55.9)),
    (-1.07839, 0.497, None),
    (-0.98875, 0.345, (1.544, 55.9)),  # 10
    (-18.4502, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.804791, 1.5051e-02, 3.06131e-02, -5.40847e-02, 5.53797e-02, -3.36573e-02, 5.15173e-03, 0.0),
    2: (-1.0, -6.12298e-03, 4.82198e-02, -5.1516e-02, -5.85889e-02, 1.18791e-01, -5.35846e-02, 0.0),
    4: (-10.0, -5.50116e-02, 1.77356e-01, -2.83564e-01, 2.15582e-01, -1.07113e-01, 8.38942e-02, 0.0),
    5: (-1.0, -8.91182e-02, 8.72488e-02, -1.4184e-01, 3.06101e-02, 3.27214e-02, 4.06113e-03, 0.0),
    6: (2.99994, -3.09675e-01, 6.47383e-02, -1.72737e-01, 2.20109e-01, -2.50722e-02, 5.01595e-04, 0.0),
    7: (-1.0, -2.90351e-01, 1.8676e-01, -1.1697e-01, 8.04911e-02, -4.26514e-03, -5.87485e-03, 0.0),
    8: (-1.0, -1.4297e-01, 7.29719e-02, 9.44155e-03, -1.92238e-02, 6.45602e-03, -7.78351e-04, 0.0),
    9: (-0.757505, 9.22654e-02, -3.20087e-02, 3.61147e-02, -1.09229e-02, 1.20034e-03, -3.41938e-05, 0.0),
    10: (-1.9602, 1.1656e-01, -4.2471e-02, 7.57437e-03, -6.75179e-04, 5.24733e-05, -4.13325e-06, 9.10163e-09),
    11: (-1.0, 3.15738e-02, -1.60778e-02, 2.03632e-03, 1.62791e-05, -2.09779e-05, -1.81226e-06, 4.02385e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
