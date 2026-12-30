"""Projection lens, 7 elements, 4.8 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0050854, -0.00049964, 2.1028e-05, -5.0122e-07),
    4: (0.0, 0.0061793, -0.0008088, 2.1413e-05, -7.9539e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.938, 0.65, 1.816),  # 1
    (4.534, 1.122, None),
    (8.892, 0.75, 1.834),
    (4.091, 2.005, None),
    (-1003.332, 4.742, 1.9037),  # 5
    (-8.889, 1.936, None),
    (0.0, 2.925, None),
    (-34.416, 1.662, 1.883),
    (-9.555, 1.479, None),
    (77.78, 0.6, 1.8467),  # 10
    (5.696, 2.945, 1.497),
    (-10.401, 4.769, None),
    (13.645, 2.582, 1.8348),
    (-67.435, 4.373, None),
    (0.0, 0.001493345, None),  # 15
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
