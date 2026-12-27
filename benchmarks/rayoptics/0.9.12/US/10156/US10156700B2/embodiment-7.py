"""US10156700B2/embodiment-7: miniature camera lens, 6 elements, 3.826 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.826 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.177, None),  # 1: stop
    (2.451628472, 0.456, (1.565, 58)),
    (7.593955211, 0.605, None),
    (9.20476938, 0.23, (1.65, 21.4)),
    (4.101911628, 0.081, None),  # 5
    (8.266818278, 0.72, (1.565, 58)),
    (-25.5153165, 0.284, None),
    (-4.110161954, 0.741, (1.565, 58)),
    (-1.10031385, 0.057, None),
    (-0.852339838, 0.399, (1.65, 21.4)),  # 10
    (-1.109749857, 0.05, None),
    (2.197528479, 0.892, (1.583, 30.2)),
    (1.019069274, 0.7, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.581, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.708971, 5.687816e-02, -2.726341e-02, 1.566366e-02, -1.079401e-02, 0.0, 0.0),
    3: (0.2366389, -8.721802e-03, -1.657761e-02, 9.455618e-03, -1.226395e-02, 0.0, 0.0),
    4: (-50.0, -5.793894e-02, -1.055616e-02, -4.356157e-03, -9.042318e-03, 0.0, 0.0),
    5: (-21.08209, -4.239361e-02, 1.344941e-02, -1.287968e-02, 2.260505e-03, 0.0, 0.0),
    6: (-50.0, -4.739335e-02, 9.539779e-03, 4.180823e-03, -1.93654e-03, 0.0, 0.0),
    7: (50.0, -3.104705e-02, -4.275211e-03, -1.116079e-03, -1.320171e-03, 0.0, 0.0),
    8: (-8.505141, -3.65336e-02, -7.299408e-04, -2.048637e-03, -1.32217e-03, 0.0, 0.0),
    9: (-3.098627, -5.896215e-02, 8.525515e-04, 2.330987e-03, -5.259619e-04, 0.0, 0.0),
    10: (-3.307933, -3.670965e-02, 5.668904e-03, -2.711504e-04, -2.036266e-04, -4.185495e-05, -6.120895e-05),
    11: (-2.9653, -1.310974e-02, 8.713727e-04, -4.868056e-04, -9.688778e-05, -1.134496e-05, 1.120284e-05),
    12: (-18.96969, -2.07599e-02, 1.455101e-03, -5.434359e-04, 2.943673e-05, 1.910955e-05, -2.29183e-06),
    13: (-4.723456, -1.628749e-02, 2.125293e-03, -2.267018e-04, 2.292451e-06, 1.263752e-06, -7.065258e-08),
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
