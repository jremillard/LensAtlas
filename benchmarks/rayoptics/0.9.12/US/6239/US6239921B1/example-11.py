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
    1: (0.0, 0.0026468, -0.00017738, 4.6293e-06),
    2: (0.0, -0.00010075, -5.8352e-05, -5.4769e-05),
    9: (0.0, -0.00053743, 0.00011163, 4.3934e-07),
    10: (0.0, 0.0015771, 0.00011216, 5.2257e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.669, 1.0, 1.5251),  # 1
    (3.184, 4.546, None),
    (11.731, 1.859, 1.85),
    (-13.911, 2.535, None),
    (0.0, 1.2, None),  # 5
    (18.535, 2.599, 1.7725),
    (-4.578, 0.75, 1.84666),
    (38.938, 2.807, None),
    (6.681, 2.305, 1.5251),
    (-12.665, 0.5, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 1.999849, None),  # 12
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
