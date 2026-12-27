"""US8947790B2/embodiment-4: miniature camera lens, 5 elements, 3.66 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.66 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.322, None),  # 1: stop
    (1.424, 0.457, (1.572, 56.5)),
    (2.2, 0.044, None),
    (1.705, 0.244, (1.639, 23.5)),
    (1.832, 0.518, None),  # 5
    (-5.434, 0.378, (1.544, 55.9)),
    (-3.536, 0.487, None),
    (18.942, 0.282, (1.639, 23.5)),
    (7.859, 0.184, None),
    (1.727, 0.837, (1.535, 55.7)),  # 10
    (1.367, 0.4, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.028479, -8.1841e-03, 9.9546e-02, -2.3576e-01, 3.2495e-01, -1.9965e-01, 4.0298e-02, 7.1664e-03),
    3: (-30.0, -1.0481e-01, -1.1432e-01, 8.0771e-01, -1.3801e+00, 1.2194e+00, -4.8656e-01, -8.0148e-03),
    4: (-9.3291, -2.4529e-01, 5.249e-02, 7.0136e-01, -1.1822e+00, 9.5751e-01, -3.959e-01, -1.3886e-02),
    5: (-1.5528, -5.3452e-02, -3.1819e-03, 3.1605e-01, -4.234e-02, -3.1329e-01, 3.0965e-01, -4.5099e-02),
    6: (-0.79225, -9.7504e-02, -2.069e-01, -1.7152e-01, 2.0897e+00, -5.0448e+00, 5.2751e+00, -1.9254e+00),
    7: (-14.888, -1.1243e-01, -8.0189e-02, -5.6278e-01, 1.9203e+00, -2.6585e+00, 1.7441e+00, -4.1766e-01),
    8: (-2.5971, 3.3493e-01, -6.1619e-01, 5.8315e-01, -3.9327e-01, 1.5498e-01, -3.0651e-02, 2.3607e-03),
    9: (-6.1354, 1.4094e-01, -1.8482e-01, 9.2334e-02, -3.7962e-02, 1.2217e-02, -2.1742e-03, 1.5016e-04),
    10: (-3.957, -3.2816e-01, 2.014e-01, -7.2049e-02, 1.6719e-02, -2.4306e-03, 1.9968e-04, -7.0451e-06),
    11: (-4.1153, -1.5222e-01, 8.4598e-02, -3.8379e-02, 1.1309e-02, -1.9639e-03, 1.7957e-04, -6.5937e-06),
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
