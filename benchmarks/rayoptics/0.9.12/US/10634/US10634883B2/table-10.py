"""Wide-angle lens, 3 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-0.387, 0.0, 0.0),
    5: (0.0, -0.230521, -0.0459098),
    6: (0.0, 0.0690082, -0.122032),
    7: (0.0, 0.000144628, -0.0299859),
    8: (0.0, 0.129356, 0.0960613),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.571, 0.33, 1.5311),  # 1
    (0.827, 0.69, None),
    (0.0, 0.06, None),
    (0.0, 0.03, None),
    (1.896, 0.85, 1.5311),  # 5
    (-0.903, 0.11, None),
    (-10.596, 0.44, 1.5311),
    (-2.258, 1.52, None),  # 8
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
