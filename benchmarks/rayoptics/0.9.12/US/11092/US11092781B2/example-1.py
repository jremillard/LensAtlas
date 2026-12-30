"""Camera lens, 4 elements, 2.1 mm, f/0.9895. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0, -0.0438, 0.43475, -0.9248, 1.04091, -0.44),
    7: (-5.1599, -0.5809, 1.49026, -1.9672, 1.30011, -0.3324),
    9: (-1.0, -0.0755, 0.24444, -0.2012, 0.05553, -0.0049),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.102, None),  # 1
    (1.301, 0.637, 1.535),
    (1.54, 0.188, None),
    (2.248, 0.405, 1.535),
    (-10.384, 0.271, None),  # 5
    (-1.689, 0.67, 1.535),
    (-0.639, 0.1, None),
    (-2.43, 0.53, 1.535),
    (4.608, 0.5, None),
    (0.0, 0.107, 1.508),  # 10
    (0.0, 0.102, None),  # 11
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
