"""US9519122B2/table-13: miniature camera lens, 6 elements, 4.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.8 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.404, 0.848, (1.514, 56.8)),
    (-3.498, 0.11, None),
    (-2787.212, 0.436, (1.607, 26.6)),
    (2.439, 0.394, None),  # 5
    (304.487, 0.307, (1.614, 25.6)),
    (-52.037, 0.605, None),
    (-3.001, 0.563, (1.53, 55.8)),
    (-2.705, 0.07, None),
    (2.132, 0.466, (1.53, 55.8)),  # 10
    (-22.727, 0.27, None),
    (-11.232, 0.42, (1.53, 55.8)),
    (1.632, 0.7, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.303, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.93372, -8.0618e-03, -1.2267e-02, -3.5359e-03, -1.4165e-02, 0.0, 0.0),
    3: (-15.625, -3.5073e-02, -4.8821e-02, 6.9505e-03, -2.4641e-04, 0.0, 0.0),
    4: (61.0, -1.3457e-02, -4.3776e-02, -8.4007e-03, 2.8894e-02, -3.5639e-03, 0.0),
    5: (-2.5626, -3.3257e-03, 2.6953e-03, -1.3309e-02, 6.3194e-03, 0.0, 0.0),
    6: (-92.0, -2.6719e-03, 6.2888e-03, 2.6201e-03, -1.0786e-03, 0.0, 0.0),
    7: (-1.0, 1.1841e-02, -4.0568e-02, 3.7213e-02, -1.6924e-02, 5.0552e-03, 0.0),
    8: (-47.995, 1.5333e-02, -4.6319e-02, 1.4746e-02, -6.506e-03, -6.7856e-05, 0.0),
    9: (0.87077, -1.3264e-02, 1.5193e-02, -5.3305e-03, -4.4241e-04, 1.4751e-04, 0.0),
    10: (-14.899, -6.7366e-02, 1.9374e-02, -6.7676e-04, -9.4968e-04, 1.2432e-04, 3.2246e-06),
    11: (-1.0, -3.7931e-04, 3.9602e-03, -1.8353e-03, 1.7089e-04, 3.3377e-06, 0.0),
    12: (-47.0, -5.8189e-03, 2.2423e-03, -7.7337e-05, -8.4954e-06, -3.5128e-07, -2.178e-08),
    13: (-5.8804, -2.8743e-02, 4.1995e-03, -2.9756e-04, -3.803e-06, 2.045e-06, -1.0926e-07),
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
