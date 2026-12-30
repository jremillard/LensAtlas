"""Camera lens, 5 elements, 5.17 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0049248, -0.00022014, 4.0538e-06, 0.0, 0.0),
    4: (0.0, 0.0070371, 0.00045354, -3.2645e-05, 0.0, 0.0),
    9: (0.0, 0.00068906, 9.9755e-05, -9.028e-06, 5.5126e-07, 0.0),
    10: (0.0, 0.0031522, -5.4614e-05, 5.2142e-05, -7.6446e-06, 4.5022e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.531, 2.678, 1.84666),  # 1
    (6.173, 0.121, None),
    (7.73, 1.0, 1.5251),
    (2.587, 4.829, None),
    (0.0, 1.013, None),  # 5
    (-89.469, 0.75, 1.7985),
    (6.019, 3.302, 1.7725),
    (-6.659, 1.017, None),
    (5.852, 2.872, 1.5251),
    (250.706, 1.017, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 2.000472, None),  # 12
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
