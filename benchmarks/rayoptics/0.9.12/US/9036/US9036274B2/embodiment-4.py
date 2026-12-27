"""US9036274B2/embodiment-4: miniature camera lens, 5 elements, 1.98 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.98 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.749, 0.362, (1.544, 55.9)),  # 1
    (3.276, 0.022, None),
    (0.0, 0.087, None),  # 3: stop
    (1.061, 0.22, (1.64, 23.3)),
    (1.031, 0.156, None),  # 5
    (33.302, 0.659, (1.544, 55.9)),
    (-0.614, 0.057, None),
    (-0.428, 0.324, (1.64, 23.3)),
    (-0.763, 0.063, None),
    (0.774, 0.4, (1.535, 56.3)),  # 10
    (0.611, 0.5, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.1642, -3.7894e-02, 2.5211e-01, -1.4427e+00, 4.3955e+00, -6.0522e+00, 8.1112e-02, 0.0),
    2: (-18.746, -7.927e-01, 2.343e+00, -3.9239e+00, -1.9397e+00, 6.5976e+00, -1.452e-01, 0.0),
    4: (-9.1517, -6.4666e-01, -6.4031e-01, 2.0725e+00, -7.7988e+00, 1.085e+00, 1.5401e-01, 0.0),
    5: (-2.5144, -7.7576e-01, -2.1794e-01, 9.5646e-01, -8.8081e-01, -2.3421e+00, 9.7944e-01, 0.0),
    6: (-1.0, -1.9471e-01, -1.6036e-01, -1.2069e+00, 2.8182e+00, 2.7789e+00, -7.9853e+00, -1.9312e+00),
    7: (-0.75294, 2.5035e-01, 7.0897e-02, -4.8442e-01, -6.4993e-02, 2.1259e+00, -1.5303e+00, 0.0),
    8: (-2.4188, -1.4215e-01, -6.7551e-02, 1.0959e+00, -1.8087e+00, 1.1813e+00, 1.8265e+00, -1.9756e+00),
    9: (-0.81257, 5.8856e-01, -5.9614e-01, 3.6856e-01, 2.7204e-01, -1.5575e-01, -1.0132e-01, 1.5568e-01),
    10: (-5.2411, -2.547e-01, 7.8537e-03, 2.3201e-02, 4.1871e-02, -1.8492e-02, -3.142e-03, 1.9433e-03),
    11: (-3.4847, -2.2366e-01, 1.036e-01, -5.1852e-02, 1.4131e-02, -2.5508e-03, 6.6838e-04, 0.0),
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
