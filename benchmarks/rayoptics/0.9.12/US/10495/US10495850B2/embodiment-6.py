"""US10495850B2/embodiment-6: miniature camera lens, 6 elements, 5 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.344, 0.6, (1.673, 32.2)),  # 1
    (2.625, 1.603, None),
    (4.395, 3.0, (1.804, 46.5)),
    (-11.61, 0.049, None),
    (0.0, 0.04, None),  # 5: stop
    (8.617, 0.4, (1.669, 19.5)),
    (3.555, 0.32, None),
    (-172.414, 1.439, (1.544, 56)),
    (-2.341, 0.04, None),
    (2.953, 0.449, (1.614, 26)),  # 10
    (2.111, 1.437, None),
    (9.159, 0.474, (1.614, 26)),
    (2.888, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.443, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-2.7781, -3.7247e-02, 1.2094e-02, -1.346e-03, 0.0, 0.0, 0.0, 0.0),
    7: (0.54069, -4.9669e-02, 1.3444e-03, 1.0146e-02, 1.8124e-03, -8.8089e-04, 0.0, 0.0),
    8: (90.0, -2.7609e-02, 1.953e-02, -5.2488e-02, 4.6777e-02, -1.089e-02, 0.0, 0.0),
    9: (-0.46613, -1.6276e-02, 4.9025e-03, -3.3737e-03, 6.3282e-04, 1.3611e-04, -2.7773e-06, 0.0),
    10: (-13.303, 1.5229e-02, -3.2073e-02, 1.6934e-02, -6.0231e-03, 1.2584e-03, -1.214e-04, 0.0),
    11: (-2.6021, -1.1936e-02, -6.2789e-03, 4.4235e-03, -1.4138e-03, 2.5811e-04, -2.6536e-05, 1.1901e-06),
    12: (1.1403, -9.0634e-02, 3.135e-02, -9.0383e-03, 2.0095e-03, -2.6864e-04, 1.8861e-05, -5.3844e-07),
    13: (-10.629, -5.4402e-02, 1.7988e-02, -5.0728e-03, 9.6571e-04, -1.148e-04, 7.7486e-06, -2.2239e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
