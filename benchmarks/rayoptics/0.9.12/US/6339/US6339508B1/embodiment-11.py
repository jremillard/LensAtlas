"""Camera lens, 5 elements, 4.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.001109, 4.5664e-05, -6.2569e-06, 0.0),
    10: (0.0, 0.0028944, -0.00012487, 1.605e-05, -5.7076e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (331.274, 0.97, 1.58313),  # 1
    (4.498, 8.19, None),
    (0.0, 1.0, None),
    (32.504, 1.52, 1.7859),
    (-14.192, 3.38, None),  # 5
    (5.414, 3.3, 1.60311),
    (-9.668, 0.8, 1.7847),
    (5.633, 1.83, None),
    (6.853, 2.37, 1.58913),
    (-10.837, 1.25, None),  # 10
    (0.0, 0.83, 1.51633),
    (0.0, 1.33, 1.54771),
    (0.0, 0.5, None),
    (0.0, 0.62, 1.51633),
    (0.0, 1.02, None),  # 15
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
