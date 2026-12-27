"""US9488807B2/embodiment-1: miniature camera lens, 5 elements, 5.98 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.98 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.07, None),  # 1: stop
    (2.44, 1.513, (1.527, 55.7)),
    (4.436, 0.301, None),
    (2.046, 0.33, (1.62, 23.5)),
    (2.5, 0.875, None),  # 5
    (-6.735, 1.117, (1.62, 23.5)),
    (17.073, 0.137, None),
    (3.343, 0.886, (1.527, 55.7)),
    (-2.555, 0.302, None),
    (-1.857, 0.5, (1.527, 55.7)),  # 10
    (6.75, 0.2, None),
    (0.0, 0.26, (1.51, 64.2)),
    (0.0, 0.564, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.521, 2.2909e-02, -4.457e-03, 2.2754e-03, -3.7784e-04, -8.1699e-05, 4.0132e-05, -4.1896e-06),
    3: (3.7605, -3.9338e-02, 1.8513e-02, -1.5644e-02, 9.4147e-03, -3.4797e-03, 6.8044e-04, -5.5551e-05),
    4: (-2.5517, 4.0345e-03, -1.9969e-02, 1.7085e-02, -1.3695e-02, 6.3616e-03, -1.4997e-03, 1.4482e-04),
    5: (-25.148, 1.6936e-01, -2.1628e-01, 1.9649e-01, -1.2644e-01, 5.1697e-02, -1.1844e-02, 1.1663e-03),
    6: (12.647, -1.8053e-02, 6.7674e-03, -9.467e-03, 1.055e-02, -6.6365e-03, 2.1996e-03, -3.0328e-04),
    7: (81.166, -9.297e-02, 1.5266e-02, -1.206e-03, 9.1945e-04, -3.2015e-04, 6.6599e-06, 4.2351e-06),
    8: (-1.1164, -6.5159e-02, -5.7916e-03, 2.6073e-03, -7.5684e-03, 5.6594e-03, -1.6583e-03, 1.7273e-04),
    9: (-1.2137, 1.1078e-01, -4.7553e-02, -8.8012e-04, 6.1641e-03, -1.9054e-03, 2.504e-04, -1.2591e-05),
    10: (-7.6767, -3.6619e-03, -9.7065e-03, 5.9893e-03, -1.1743e-03, 8.6082e-05, 2.1375e-07, -2.1001e-07),
    11: (4.0338, -2.5283e-02, -3.1823e-04, 2.0466e-03, -7.1105e-04, 1.1089e-04, -8.4185e-06, 2.4777e-07),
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
