"""US8542448B2/example-1: miniature camera lens, 5 elements, 7.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.95 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (4.4215, 0.8769, (1.68986, 53.2)),
    (-104.213, 0.3314, None),
    (-10.7061, 0.65, (1.63171, 23.3)),
    (10.4605, 0.4948, None),  # 5
    (4.9474, 0.7153, (1.68986, 53.2)),
    (6.895, 1.4944, None),
    (-35.6161, 1.4569, (1.53112, 55.4)),
    (-1.6266, 0.1, None),
    (74.9982, 0.6783, (1.50956, 56.5)),  # 10
    (1.3907, 1.321, None),
    (0.0, 0.3, (1.51825, 64.1)),
    (0.0, 1.2337, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (2.0754717, 1.1290395e-04, -7.3269681e-03, -3.6680888e-03, 9.4906587e-03, -1.003785e-02, 2.0306165e-03, 1.7848515e-03, -8.7171784e-04),
    3: (19.770211, 1.5728031e-03, -1.2524534e-02, 7.0770828e-03, -2.3254781e-03, 1.4642568e-03, -9.1401689e-04, -1.3511042e-03, 5.9710251e-04),
    4: (13.666653, 3.733909e-03, -3.1624302e-03, 1.0575882e-02, 4.4986125e-04, 4.845593e-03, -5.774406e-03, -7.6362498e-04, 1.0261615e-03),
    5: (7.5841699, 2.1654766e-03, -2.1814879e-02, 1.9479326e-02, 3.5799863e-03, -2.0625104e-03, -2.2137855e-03, 3.3697069e-04, 1.6334771e-04),
    6: (-16.961615, -5.3528334e-03, -1.1769306e-02, -4.3858557e-04, 2.4341782e-03, 1.6051221e-03, -1.614704e-03, 7.6781501e-04, -1.746069e-04),
    7: (-35.697777, -1.9747895e-03, -9.6581041e-03, 2.5092606e-04, -2.4043987e-05, 1.7127007e-04, 2.0050498e-04, 7.6923123e-05, -3.6447859e-05),
    8: (98.998776, 2.5168453e-03, -7.6949763e-03, 6.276352e-03, -1.4836789e-03, -5.7172387e-04, 9.1173148e-05, 5.8509546e-05, -1.5806341e-05),
    9: (-6.0184699, -1.8822518e-02, 2.3627949e-03, 1.885026e-03, 4.3143776e-04, -4.7058571e-04, 8.0323321e-05, -7.2832467e-06, 1.0118146e-06),
    10: (-100.9677, -3.0297508e-02, -6.576789e-03, 2.0174633e-03, -1.0761719e-04, 8.9173214e-05, 1.3881468e-05, -9.1742084e-06, 7.4271289e-07),
    11: (-5.2350629, -3.9204568e-02, 4.4238412e-03, -6.8582624e-04, 1.031489e-03, -5.0249936e-04, 9.5536679e-05, -6.7273505e-06, -4.1834894e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
