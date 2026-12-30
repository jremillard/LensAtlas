"""Small wide-angle lens, 3 elements, 1.04 mm, f/3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0553, -0.0009938, 0.00168, -0.0002128),
    2: (-0.7479, 0.2893, -0.2182, -0.02124, 0.01118),
    3: (-0.0703, 0.2037, -0.2505, 0.2143, -0.08986),
    6: (0.6717, -0.07013, 0.06535, -0.1073, 0.0),
    7: (-2.0091, -0.008487, 0.06794, -0.02812, 0.06274),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.683, 0.7, 1.5251),  # 1
    (0.793, 0.814, None),
    (1.329, 1.63, 1.6073),
    (1.652, 0.668, None),
    (0.0, 0.5, None),  # 5
    (1.46, 2.347, 1.5251),
    (-0.716, 0.5, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 9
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
