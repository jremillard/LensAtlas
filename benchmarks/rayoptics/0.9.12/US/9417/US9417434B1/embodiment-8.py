"""US9417434B1/embodiment-8: miniature camera lens, 6 elements, 4.66 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.66 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.949, 0.799, (1.535, 56.3)),  # 1
    (-20.772, -0.039, None),
    (0.0, 0.298, None),  # 3: stop
    (4.556, 0.369, (1.639, 23.5)),
    (1.798, 0.434, None),  # 5
    (18.553, 0.606, (1.535, 56.3)),
    (-4.059, 0.62, None),
    (-0.997, 0.33, (1.65, 21.4)),
    (-1.092, 0.085, None),
    (3.96, 0.8, (1.65, 21.4)),  # 10
    (2.148, 0.185, None),
    (-3.629, 0.38, (1.544, 55.9)),
    (-3.378, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.185, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.030968, -4.635e-03, -1.0394e-03, -1.9233e-03, -4.4167e-03, 4.3445e-03, -2.1142e-03),
    2: (-1.0, -1.1412e-02, 1.2379e-02, -1.1489e-02, -6.1174e-03, 7.8028e-03, -2.8363e-03),
    4: (-30.063, -5.3353e-02, 6.8438e-02, -5.3124e-02, 2.3581e-02, -2.2589e-03, -9.3142e-04),
    5: (-5.2376, -3.5596e-03, 4.9993e-02, -1.2824e-02, -1.952e-02, 3.0118e-02, -7.6784e-03),
    6: (-1.0, -4.0653e-02, 2.8047e-04, 8.7258e-03, -1.1017e-04, -1.2327e-02, 9.203e-03),
    7: (-6.9896, -1.7857e-02, -4.3382e-03, 6.7166e-03, -3.7016e-03, -2.181e-03, 1.1466e-03),
    8: (-3.9639, 4.2721e-02, -4.6185e-02, 1.6987e-02, -7.9894e-03, 3.3719e-03, -1.237e-03),
    9: (-4.3395, 3.8342e-02, -3.7278e-02, 1.0144e-02, -9.4406e-04, 2.1342e-04, -5.1595e-05),
    10: (-10.543, -9.1584e-02, 1.8251e-02, -1.0416e-02, 9.0438e-04, 4.751e-04, -7.963e-05),
    11: (-34.565, -7.7817e-02, 8.1848e-03, 8.0418e-04, -4.7424e-04, 3.9577e-05, 5.8836e-07),
    12: (-21.865, -1.0305e-02, 7.534e-03, -8.5049e-04, -2.3109e-06, 8.8908e-06, -4.7175e-07),
    13: (-90.0, 6.0636e-02, -1.9725e-02, 2.6329e-03, 1.4497e-06, -3.5986e-05, 2.9191e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
