"""Near-infrared lens, 4 elements, 1.0588 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.19, -4.8, 13.6),
    4: (0.0, 0.208, 0.0, 0.0),
    5: (0.0, -3.58, 0.0, 0.0),
    6: (0.0, 0.028, 0.0, 0.0),
    7: (0.0, 0.0364, 0.0, 0.0),
    8: (0.0, -0.373, 0.0384, 0.0),
    9: (0.0, 0.529, -0.475, 0.267),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, 1.6175),  # 1
    (-1.02391, 0.0, None),
    (0.0, 0.02, None),
    (0.604434, 0.3, 1.6175),
    (0.367997, 0.195861, None),  # 5
    (-0.52892, 0.3, 1.6175),
    (-0.76577, 0.05, None),
    (0.76423, 0.5, 1.6175),
    (-1.40872, 0.4, None),  # 9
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
