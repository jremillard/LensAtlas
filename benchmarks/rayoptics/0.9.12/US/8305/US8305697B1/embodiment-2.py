"""US8305697B1/embodiment-2: miniature camera lens, 5 elements, 4.27 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.27 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.26, None),  # 1: stop
    (1.5853, 0.765, (1.535, 56.3)),
    (-12.8018, 0.079, None),
    (-9.8159, 0.25, (1.633, 23.4)),
    (6.4403, 0.571, None),  # 5
    (-3.0547, 0.48, (1.633, 23.4)),
    (-10.5445, 0.205, None),
    (-2.79935, 0.761, (1.535, 56.3)),
    (-0.93178, 0.459, None),
    (-4.6011, 0.57, (1.535, 56.3)),  # 10
    (1.81627, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.153, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.96439, 1.88481e-01, -1.33111e-01, 1.14492e-01, -7.34828e-02, 3.35452e-02, -2.00989e-02),
    3: (-12.743, -7.18994e-03, 5.8048e-02, -1.86677e-01, 1.95167e-01, -1.26863e-01, 3.49646e-02),
    4: (-76.116, -3.95357e-03, 1.62868e-02, 1.25411e-01, -3.73918e-01, 3.91886e-01, -1.23665e-01),
    5: (-18.054, -1.32548e-02, 8.94602e-02, -2.11674e-01, 4.72995e-01, -5.66713e-01, 2.9123e-01),
    6: (1.0, -2.42877e-01, -9.36136e-02, 1.07485e-01, -3.80119e-02, -2.14114e-02, 0.0),
    7: (1.0, -1.63651e-01, 1.27586e-03, 7.26913e-02, -5.72193e-02, 1.99457e-02, 0.0),
    8: (2.80205, -5.23742e-02, 1.59265e-01, -1.68078e-01, 1.29957e-01, -6.80654e-02, 1.6077e-02),
    9: (-2.65025, -1.18345e-01, 1.31882e-01, -7.44531e-02, 2.84052e-02, -9.76487e-03, 1.81864e-03),
    10: (-12.9159, 6.89685e-02, -4.66887e-02, 1.11175e-02, -5.89653e-04, -1.34402e-04, 1.44732e-05),
    11: (-10.5451, -2.60282e-02, 8.55299e-03, -4.25612e-03, 9.81447e-04, -1.00996e-04, 3.61699e-06),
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
