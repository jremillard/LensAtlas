"""Miniature camera lens, 7 elements, 6.944 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.23081, -0.0014057, 0.0035148, -0.013845, 0.023374, -0.021968, 0.012212, -0.0040025, 0.00071506, -5.3843e-05),
    2: (0.0, -0.0052403, -0.01259, 0.044015, -0.068747, 0.06478, -0.037802, 0.013298, -0.0025698, 0.00020849),
    3: (0.0, -0.015478, 0.0046326, 0.012895, -0.02566, 0.027572, -0.017829, 0.0068921, -0.0014451, 0.0001254),
    4: (0.0, -0.0074065, 0.018626, -0.069027, 0.16354, -0.21509, 0.16702, -0.076121, 0.018868, -0.0019615),
    5: (0.0, -0.0079073, -0.030665, 0.072819, -0.10737, 0.096089, -0.053174, 0.01752, -0.0030615, 0.00020713),
    6: (0.0, -0.16691, 0.27778, -0.3091, 0.21825, -0.096893, 0.02419, -0.0021966, -0.00026569, 5.0862e-05),
    7: (0.0, -0.1632, 0.25257, -0.30973, 0.27342, -0.17432, 0.07702, -0.022264, 0.0037975, -0.00029071),
    8: (0.0, -0.029793, -0.0057529, 0.024496, -0.028296, 0.018024, -0.0070717, 0.0016879, -0.00022018, 1.1861e-05),
    9: (0.0, 0.0022961, -0.018739, 0.01682, -0.010327, 0.0037608, -0.00077319, 6.714e-05, 1.5916e-06, -4.2967e-07),
    10: (0.0, -0.027788, 0.0065606, -0.00091708, 0.00010164, -3.7481e-05, 4.5871e-05, -3.0446e-06, 2.6324e-07, -8.5488e-09),
    11: (0.68228, -0.055103, 0.0077134, -0.0015864, 0.00043134, -0.0001194, 2.4613e-05, -2.9223e-06, 1.7625e-07, -4.2113e-09),
    12: (0.0, -0.026114, 0.0013997, -9.9541e-05, 2.5699e-05, -5.6711e-06, 7.7368e-07, -6.5419e-08, 3.0889e-09, -6.0901e-11),
    13: (0.0, -0.036949, 0.0074699, -0.0007203, 3.8214e-05, -8.5624e-07, -1.7728e-08, 1.6623e-09, -4.1018e-11, 3.6601e-13),
    14: (-9.5721, -0.031053, 0.0047574, -0.00032726, -6.8163e-07, 1.791e-06, -1.3609e-07, 4.8771e-09, -8.7146e-11, 6.1782e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.373, 0.953, 1.4959),  # 1
    (9.659, 0.1, None),
    (9.707, 0.315, 1.6359),
    (6.756, 0.51, None),
    (-11.705, 0.583, 1.5438),  # 5
    (-13.341, 0.03, None),
    (10.261, 0.383, 1.67),
    (15.769, 0.792, None),
    (-12.025, 0.464, 1.5661),
    (-13.635, 0.328, None),  # 10
    (5.74, 1.107, 1.5438),
    (5.769, 0.601, None),
    (-9.581, 0.623, 1.5438),
    (7.635, 0.335, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.466, None),  # 16
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
