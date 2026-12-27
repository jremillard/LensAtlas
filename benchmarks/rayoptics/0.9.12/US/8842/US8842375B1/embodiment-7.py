"""US8842375B1/embodiment-7: miniature camera lens, 5 elements, 3.97 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.97 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.681, 0.501, (1.542, 62.9)),  # 1
    (3.898, 0.078, None),
    (0.0, 0.302, None),  # 3: stop
    (2.605, 0.259, (1.633, 23.4)),
    (1.84, 0.178, None),  # 5
    (38.57, 0.689, (1.535, 56.3)),
    (-1.781, 0.211, None),
    (-1.17, 0.379, (1.633, 23.4)),
    (-1.831, 0.221, None),
    (2.615, 1.154, (1.557, 47.2)),  # 10
    (1.709, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.8958, 8.4356e-02, -8.7622e-03, 2.5356e-02, -3.0543e-02, 3.1742e-02, -1.2613e-02, 0.0),
    2: (-1.6885, -1.5224e-02, -1.3907e-02, 6.6727e-02, -1.0538e-01, 6.183e-02, -1.3464e-02, 0.0),
    4: (-19.307, -6.225e-02, -1.5185e-01, -2.2909e-02, 1.5683e-01, -1.288e-01, 2.979e-02, 0.0),
    5: (1.1552, -1.6464e-01, 2.6756e-02, -1.5208e-01, 2.5512e-01, -2.0456e-01, 5.7738e-02, 0.0),
    6: (-27.867, 8.5593e-03, 2.3014e-02, 6.2864e-02, -7.0769e-02, 1.4303e-02, 2.1935e-03, 0.0),
    7: (-9.0431, -1.3126e-01, -6.578e-02, 2.4233e-01, -1.1646e-01, 1.4027e-02, 7.2282e-04, 0.0),
    8: (-4.0623, 2.0475e-03, -4.2719e-01, 8.7547e-01, -6.6036e-01, 2.3117e-01, -3.1882e-02, 0.0),
    9: (-10.058, -2.7665e-01, 2.1638e-01, -8.4047e-02, 4.2282e-02, -1.5135e-02, 1.9392e-03, 0.0),
    10: (-10.49, -2.9369e-01, 1.8978e-01, -8.7351e-02, 2.5971e-02, -3.8344e-03, 1.7788e-04, 5.7734e-06),
    11: (-0.62232, -1.7793e-01, 7.0988e-02, -2.3457e-02, 5.1351e-03, -7.1498e-04, 5.6592e-05, -1.9635e-06),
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
