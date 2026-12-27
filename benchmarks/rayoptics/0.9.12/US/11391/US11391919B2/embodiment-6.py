"""US11391919B2/embodiment-6: telephoto lens, 6 elements, 14.38 mm, f/3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 14.38 / 3.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.866, None),  # 1
    (2.975, 1.393, (1.534, 55.9)),
    (20.582, 0.141, None),
    (18.24, 0.27, (1.614, 26)),
    (4.634, 0.555, None),  # 5
    (-61.032, 0.26, (1.566, 37.4)),
    (4.709, 0.173, None),
    (0.0, -0.057, None),  # 8: stop
    (3.529, 0.93, (1.583, 59.5)),
    (-87.421, 1.483, None),  # 10
    (-3.431, 0.3, (1.566, 37.4)),
    (18.204, 0.157, None),
    (0.0, -0.122, None),
    (3.463, 0.477, (1.669, 19.5)),
    (7.741, 3.0, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.508, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34857, 1.1061e-03, 5.9672e-04, 1.4392e-05, -8.0983e-05, 3.7696e-05, -7.9585e-06, 7.0292e-07),
    3: (90.0, 9.1711e-03, -1.6428e-02, 1.4722e-02, -7.0844e-03, 1.8335e-03, -2.3965e-04, 1.2308e-05),
    4: (-84.143, 3.9853e-02, -7.1472e-02, 6.4573e-02, -3.1726e-02, 8.83e-03, -1.3058e-03, 7.9247e-05),
    5: (5.3103, 3.1362e-02, -7.5087e-02, 6.653e-02, -2.9835e-02, 6.5144e-03, -4.48e-04, -3.7199e-05),
    6: (-99.0, -3.9228e-02, 2.1354e-02, -5.4715e-04, -5.76e-03, 2.6736e-03, -4.4224e-04, 1.9705e-05),
    7: (-6.0039, -5.8052e-02, 5.4757e-02, -2.9781e-02, 7.239e-03, -1.1799e-04, -2.6232e-04, 3.4746e-05),
    9: (-16.251, 3.6307e-02, -1.3345e-02, 3.6432e-03, -3.5936e-04, -3.1204e-05, 0.0, 0.0),
    10: (30.195, 1.0707e-02, -1.07e-02, 5.8041e-03, -1.6001e-03, 1.439e-04, 0.0, 0.0),
    11: (-28.253, 1.4922e-03, -7.0018e-02, 5.4869e-02, -3.3012e-02, 1.4427e-02, -3.9395e-03, 5.1395e-04),
    12: (-93.703, 6.8617e-02, -7.4856e-02, 3.1067e-02, -7.7544e-03, 3.1774e-03, -1.5407e-03, 3.0287e-04),
    14: (-23.221, 5.869e-03, 1.9993e-02, -3.503e-02, 2.6822e-02, -1.0264e-02, 1.7941e-03, -9.0789e-05),
    15: (-36.202, -3.4889e-02, 3.0776e-02, -2.0718e-02, 1.0992e-02, -3.3899e-03, 4.2841e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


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
