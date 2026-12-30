"""Projection lens, 5 elements, 15.0831 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.76  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2629, 0.0012841, 5.2238e-05, -4.9978e-06, 1.1414e-07, 2.5887e-09, -1.1938e-10, 0.0),
    2: (-4.34425, -0.0010204, 0.00019378, -1.2096e-05, 4.9715e-07, -1.205e-08, 1.2804e-10, 0.0),
    8: (0.0, -0.0019043, 7.5376e-05, -5.1103e-05, 1.3235e-05, -1.5958e-06, 9.4649e-08, -2.2435e-09),
    9: (0.070606, -0.0071111, 0.00050144, -0.00028553, 7.6527e-05, -1.1521e-05, 8.8624e-07, -2.8534e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.59882, 1.946158, 1.631919),  # 1
    (-4.83673, 0.066615, None),
    (60.59833, 1.454517, 1.834),
    (-13.0373, 0.050013, None),
    (0.0, 0.0, None),  # 5
    (10.16985, 1.342347, 1.772499),
    (163.0793, 0.60942, None),
    (7.151089, 0.850136, 2.019603),
    (3.495621, 11.616, None),
    (10.65, 3.0, 1.620411),  # 10
    (60.0, 1.190511, None),
    (0.0, 0.65, 1.508469),
    (0.0, 0.709, None),  # 13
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
