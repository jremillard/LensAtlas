"""US9557524B2/embodiment-4: miniature camera lens, 5 elements, 6.04 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.04 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.2611, 0.813, (1.64, 23.3)),  # 1
    (2.48667, 0.334, None),
    (0.0, 0.15, None),  # 3: stop
    (-47.3934, 1.006, (1.544, 55.9)),
    (-2.60018, 1.17, None),  # 5
    (-3.382, 0.992, (1.544, 55.9)),
    (-2.12963, 0.475, None),
    (-0.84334, 0.959, (1.634, 23.8)),
    (-1.96392, 0.05, None),
    (2.71917, 1.939, (1.544, 55.9)),  # 10
    (-29.6964, 2.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 1.494, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.52311, -1.72755e-04, -4.03855e-04, 1.8008e-04, 1.62688e-04, 0.0, 0.0),
    2: (3.1769, -1.44517e-02, -2.07054e-02, 1.26644e-02, -7.11193e-03, 0.0, 0.0),
    4: (-90.0, -2.91633e-02, -1.10654e-02, 4.3509e-03, -6.8727e-03, 3.91678e-03, 0.0),
    5: (0.806692, -2.13342e-02, -4.06166e-03, -2.18997e-04, -5.7862e-04, -8.98896e-05, 2.76678e-06),
    6: (0.763452, -1.40298e-02, 1.89814e-04, -5.57783e-04, 2.03804e-04, 0.0, 0.0),
    7: (-0.173187, -5.12916e-03, -1.48602e-03, 2.2579e-04, -2.36862e-05, 0.0, 0.0),
    8: (-1.83378, -3.9678e-02, 1.00386e-02, -8.05941e-04, 0.0, 0.0, 0.0),
    9: (-0.982589, 1.21072e-02, -1.14956e-03, 1.99197e-04, 8.79146e-06, -3.5968e-06, 1.63187e-07),
    10: (-8.10013, -2.19741e-03, 3.51887e-04, -1.81e-04, 1.91822e-05, -8.81348e-07, 0.0),
    11: (-77.1259, 1.59275e-03, -4.7357e-04, -4.26605e-05, 6.41126e-06, -2.75483e-07, 0.0),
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
