"""US11860447B2/embodiment-2: camera lens, 5 elements, 10.47 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.47 / 2.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.256, None),  # 1: stop
    (2.703, 2.006, (1.545, 56.1)),
    (468.362, 0.067, None),
    (15.061, 0.259, (1.686, 18.4)),
    (5.635, 2.423, None),  # 5
    (-9.506, 0.503, (1.544, 56)),
    (5.366, 0.071, None),
    (0.0, 0.595, None),
    (-13.181, 0.254, (1.686, 18.4)),
    (-15.664, 0.617, None),  # 10
    (-5.282, 0.96, (1.705, 17)),
    (-4.687, 0.43, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-0.37587, -1.1139e-03, 2.6434e-03, -1.907e-03, 7.9238e-04, -1.8791e-04, 2.406e-05, -1.3079e-06, 0.0, 0.0, 0.0, 0.0),
    3: (30.858, -3.0904e-02, 1.2023e-02, 2.4167e-03, -2.5192e-03, 6.2408e-04, -6.8323e-05, 2.8609e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-55.49, -2.7508e-02, 2.025e-03, 1.3795e-02, -7.5026e-03, 1.6422e-03, -1.6186e-04, 5.8023e-06, 0.0, 0.0, 0.0, 0.0),
    5: (-17.191, 1.1158e-02, -1.2926e-02, 1.504e-02, -5.6817e-03, 5.7041e-04, 1.0213e-04, -1.7816e-05, 0.0, 0.0, 0.0, 0.0),
    6: (28.823, 2.044e-03, -1.9511e-01, 4.1113e-01, -5.05e-01, 3.5421e-01, -1.3182e-01, 2.0074e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-27.861, -9.0472e-06, -2.26e-02, -6.1582e-03, 1.9912e-02, -1.2219e-02, 2.3227e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (41.257, -1.7666e-01, 5.1246e-01, -9.102e-01, 8.3885e-01, -4.4367e-01, 1.3297e-01, -2.0449e-02, 1.216e-03, 0.0, 0.0, 0.0),
    10: (49.928, -2.1321e-01, 5.6913e-01, -8.6416e-01, 7.1744e-01, -3.5085e-01, 1.0087e-01, -1.5641e-02, 9.9996e-04, 0.0, 0.0, 0.0),
    11: (-18.179, -7.7482e-02, -4.3847e-02, 3.1348e-01, -4.49e-01, 3.3281e-01, -1.4732e-01, 4.0373e-02, -6.7182e-03, 6.2144e-04, -2.4464e-05, 0.0),
    12: (-11.628, -7.0615e-02, -3.1582e-02, 1.3224e-01, -1.4829e-01, 1.0012e-01, -4.6873e-02, 1.557e-02, -3.5626e-03, 5.2759e-04, -4.5136e-05, 1.6855e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
