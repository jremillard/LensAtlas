"""Near-infrared lens, 4 elements, 3.9999 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0316, -0.0523, -0.419),
    3: (0.0, -0.114, 0.149, 0.0),
    4: (0.0, -0.418, 0.929, 0.0),
    5: (0.0, -0.18, 0.758, 0.0),
    6: (0.0, -0.442, -2.45, 0.0),
    7: (0.0, -0.89, -0.412, 0.0),
    8: (0.0, -3.81, 2.65, 0.0),
    9: (0.0, -3.48, 7.53, -9.47),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.279, None),  # 1
    (0.953, 0.61, 1.536),
    (-2.83, 0.05, None),
    (19.1, 0.24, 1.6175),
    (1.23, 0.648, None),  # 5
    (3.54, 0.24, 1.536),
    (0.832, 0.363, None),
    (-2.21, 0.24, 1.536),
    (-11.2, 0.1, None),
    (0.0, 0.21, 1.5085),  # 10
    (0.0, 0.3, None),  # 11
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
