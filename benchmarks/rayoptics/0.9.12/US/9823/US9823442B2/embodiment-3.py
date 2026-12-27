"""US9823442B2/embodiment-3: miniature camera lens, 5 elements, 4.213 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.213 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (3.534657686, 0.471, (1.565, 58)),
    (7.81236918, 0.586, None),
    (2.822626224, 0.325, (1.65, 21.4)),
    (1.985209545, 0.264, None),  # 5
    (11.75336936, 1.196, (1.565, 58)),
    (-3.253909835, 0.293, None),
    (-2.22284353, 1.575, (1.565, 58)),
    (-1.563798275, 0.05, None),
    (1.558231198, 0.594, (1.65, 21.4)),  # 10
    (0.986694788, 1.1, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.868, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.977068, 1.098633e-02, 2.319785e-03, 2.996871e-03, -3.691859e-03, 2.091936e-03, -4.122099e-04),
    3: (21.1485, -1.238072e-02, 6.300502e-03, -9.72252e-04, -2.700887e-03, 2.191996e-03, -5.913398e-04),
    4: (-3.624664, -7.985815e-02, 9.603717e-03, -2.768694e-03, -4.948109e-03, 4.524405e-03, -1.269242e-03),
    5: (-4.92665, -2.609518e-02, -2.311708e-03, 6.602582e-04, 1.199751e-03, -6.93658e-04, 9.191768e-05),
    6: (21.58932, -1.403401e-02, 7.68582e-03, -1.263843e-03, -5.047905e-04, 1.346364e-04, -2.169741e-05),
    7: (-2.922467, -2.769946e-02, 4.277374e-03, 6.948186e-04, -5.303332e-05, 7.805994e-05, -2.072787e-05),
    8: (-7.275649, -4.962423e-02, 1.200437e-02, -8.291755e-04, -4.18342e-06, 6.047232e-05, -1.170713e-05),
    9: (-3.083961, -2.602788e-02, 2.079945e-03, -1.029695e-04, -2.753477e-05, 1.983467e-06, 7.009877e-08),
    10: (-2.369355, -3.222428e-02, 2.328226e-03, -2.902555e-04, 1.919158e-05, 1.336788e-06, -3.167806e-07),
    11: (-2.49825, -2.329897e-02, 1.677384e-03, -6.996538e-05, -2.886734e-06, 2.320962e-07, -4.89097e-09),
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
