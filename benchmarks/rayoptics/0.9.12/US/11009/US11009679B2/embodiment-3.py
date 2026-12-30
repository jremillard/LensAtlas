"""Infrared projection lens, 3 elements, 5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.26398, 0.00041118, 0.085137, 0.001054, -0.31305, 0.53893, -0.25746, 0.01588),
    4: (500.0, 0.14575, 0.29778, -1.8603, 4.0358, -4.0708, 1.6431, -0.17845),
    5: (-28.996, -1.1315, 6.7305, -28.827, -260.92, 2378.2, -2161.6, -16700.0),
    6: (2.1367, 4.8124, -58.232, 838.06, -14158.0, 150560.0, -652180.0, 345700.0),
    7: (-125.98, -3.5237, 38.053, -287.82, 1033.4, -1158.7, -1792.6, 4043.8),
    8: (-0.76695, -0.67446, 3.9725, -21.423, 65.252, -124.69, 133.27, -60.733),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.479, None),  # 1
    (0.0, -0.479, None),
    (0.96, 0.793, 1.6125),
    (-100.005, 0.573, None),
    (-0.833, 0.25, 1.6125),  # 5
    (0.669, 0.524, None),
    (-1.706, 0.818, 1.6125),
    (-0.762, 0.545, None),  # 8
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
