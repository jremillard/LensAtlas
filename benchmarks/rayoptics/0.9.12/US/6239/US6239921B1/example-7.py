"""Camera lens, 5 elements, 4.45 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0018944, -9.1951e-05, 1.8571e-06),
    2: (0.0, 0.00084518, 8.2034e-05, -4.6802e-05),
    9: (0.0, -0.00095746, 2.0191e-06, -7.7487e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-69.893, 1.685, 1.5251),  # 1
    (3.198, 4.545, None),
    (10.683, 3.339, 1.85),
    (-11.888, 1.796, None),
    (0.0, 1.738, None),  # 5
    (-9.557, 0.75, 1.7985),
    (6.619, 3.155, 1.7725),
    (-8.758, 0.429, None),
    (7.171, 1.915, 1.5251),
    (-93.076, 0.563, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 2.648601, None),  # 12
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
