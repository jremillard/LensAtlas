"""Camera lens, 9 elements, 1.16 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 0.006726419, -0.0006098451, 3.809553e-05, -1.828694e-06, 4.028924e-08),
    6: (-0.99891, 0.008911296, 0.001086895, -0.0002525046, 4.484948e-05, -6.62293e-06),
    9: (0.0, -0.004495174, 0.0003087071, -7.387043e-05, 0.0, 0.0),
    10: (0.0, 0.00297327, -2.102152e-05, -3.552921e-05, 0.0, 0.0),
    16: (0.0, -0.008103281, 0.0007473062, -5.655188e-05, 0.0, 0.0),
    17: (0.0, 0.005857227, 0.0004502287, -2.698783e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.846, 2.0, 1.773),  # 1
    (18.096, 1.01, None),
    (13.874, 0.7, 1.835),
    (4.561, 2.43, None),
    (28.861, 0.6, 1.747),  # 5
    (2.507, 2.32, None),
    (-4.523, 0.6, 1.593),
    (5.701, 0.49, None),
    (3.735, 2.5, 1.805),
    (-6.521, 2.0, None),  # 10
    (0.0, 1.0, None),
    (4.289, 1.3, 1.635),
    (-2.348, 0.3, 1.514),
    (-3.0, 0.3, 1.846),
    (6.628, 0.27, None),  # 15
    (3.52, 1.6, 1.688),
    (-4.789, 0.95, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.3, None),
    (0.0, 0.5, 1.517),  # 20
    (0.0, 0.52, None),  # 21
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
