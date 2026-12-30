"""Near-infrared lens, 4 elements, 5.15 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.82274, 0.00144808, -0.00693076, -0.000655964, 0.000296323, 9.52171e-05),
    2: (0.0, 0.00427625, 0.000907289, -0.000887061, -0.000131743, 0.00017916),
    3: (-4.40154, 0.0230637, 0.0078311, -0.00124926, -0.00256011, -0.000645226),
    4: (0.0, -0.00765724, -0.00429061, -0.00535958, -0.00470532, 0.00127995),
    6: (17.7727, -0.0660891, -0.00148968, -0.0624095, 0.0635314, -0.0456776),
    7: (-0.234674, -0.0142162, -0.0104984, 9.3253e-05, -0.00302484, 0.00109974),
    8: (0.0, 0.0644145, -0.0213558, -0.00298052, 0.00160975, 0.000624402),
    9: (0.0, 0.0127414, -0.0194175, 0.00153522, 0.000646555, -0.000111163),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.25158, 0.871, 1.5267),  # 1
    (-10.0, 0.052, None),
    (8.98839, 0.35, 1.5808),
    (4.89229, 0.287, None),
    (0.0, 1.251, None),  # 5
    (-4.88123, 0.937, 1.6178),
    (-3.69061, 0.452, None),
    (-1.71036, 0.35, 1.5267),
    (-7.0, 0.1, None),
    (0.0, 0.21, 1.5098),  # 10
    (0.0, 0.54, None),  # 11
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
