"""US11579412B2/embodiment-7: miniature camera lens, 8 elements, 6.05 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.05 / 1.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.662, None),  # 1: stop
    (2.848, 0.889, (1.544, 55.9)),
    (15.522, 0.05, None),
    (8.291, 0.28, (1.639, 23.5)),
    (4.8, 0.621, None),  # 5
    (13.91, 0.307, (1.639, 23.5)),
    (6.536, 0.076, None),
    (15.313, 0.551, (1.544, 55.9)),
    (-25.352, 0.055, None),
    (-31.159, 0.548, (1.544, 55.9)),  # 10
    (-28.293, 0.486, None),
    (4.982, 0.527, (1.544, 55.9)),
    (3.161, 0.222, None),
    (2.589, 0.637, (1.544, 55.9)),
    (-97.439, 0.989, None),  # 15
    (-17.07, 0.54, (1.544, 55.9)),
    (2.82, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.043247, -7.2354e-04, 5.1876e-03, -5.4198e-03, 3.4689e-03, -1.2455e-03, 2.4248e-04, -2.0632e-05, 0.0, 0.0),
    3: (-29.488, -6.1645e-02, 8.0348e-02, -5.9195e-02, 2.8368e-02, -8.6436e-03, 1.4993e-03, -1.1146e-04, 0.0, 0.0),
    4: (-3.1493, -8.5724e-02, 1.0117e-01, -7.1311e-02, 3.2983e-02, -9.73e-03, 1.6503e-03, -1.1864e-04, 0.0, 0.0),
    5: (1.5479, -3.7931e-02, 3.4302e-02, -2.16e-02, 9.3534e-03, -2.7984e-03, 5.2426e-04, -4.2042e-05, 0.0, 0.0),
    6: (-98.639, -4.2235e-02, 1.1058e-02, -9.8184e-03, 6.2085e-03, -2.786e-03, 7.2191e-04, -7.7402e-05, 0.0, 0.0),
    7: (-1.7126, -4.1547e-02, 1.3798e-02, -1.4085e-02, 1.0516e-02, -4.114e-03, 8.1978e-04, -6.4324e-05, 0.0, 0.0),
    8: (-0.035832, -9.2127e-03, 5.9744e-03, -1.3299e-02, 1.1441e-02, -4.462e-03, 7.6688e-04, -1.7547e-05, -9.8805e-06, 8.0523e-07),
    9: (50.0, 3.731e-02, -5.09e-02, 2.3748e-02, 5.2849e-04, -5.2292e-03, 2.2881e-03, -4.5642e-04, 4.4103e-05, -1.6468e-06),
    10: (-27.186, 3.4949e-02, -3.714e-02, -4.7288e-04, 2.12e-02, -1.5283e-02, 5.2335e-03, -9.7394e-04, 9.4856e-05, -3.7998e-06),
    11: (25.56, -1.2667e-02, 5.8655e-03, -1.1612e-02, 8.8996e-03, -3.6532e-03, 8.8272e-04, -1.2761e-04, 1.0436e-05, -3.725e-07),
    12: (-62.16, -1.5085e-02, 8.1691e-03, -2.0117e-03, -2.2742e-03, 1.7697e-03, -5.8479e-04, 1.042e-04, -9.7644e-06, 3.7844e-07),
    13: (-9.1461, -1.0569e-01, 5.3257e-02, -1.98e-02, 4.0318e-03, -1.8531e-04, -1.1134e-04, 2.7532e-05, -2.6358e-06, 9.4157e-08),
    14: (-0.68559, -3.2981e-02, 4.399e-03, -8.8376e-04, -8.3132e-04, 3.9909e-04, -7.6983e-05, 7.708e-06, -3.9063e-07, 7.856e-09),
    15: (-64.714, 6.7871e-02, -2.1938e-02, 1.9648e-03, 2.9896e-04, -1.0507e-04, 1.3501e-05, -9.3576e-07, 3.4397e-08, -5.2416e-10),
    16: (-65.972, -4.3748e-02, 3.9086e-03, 7.3118e-04, -1.798e-04, 1.7026e-05, -9.1195e-07, 2.9668e-08, -5.6168e-10, 4.8409e-12),
    17: (-1.2685, -5.9563e-02, 1.3345e-02, -2.3296e-03, 2.8396e-04, -2.3279e-05, 1.2609e-06, -4.3376e-08, 8.5886e-10, -7.4463e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
