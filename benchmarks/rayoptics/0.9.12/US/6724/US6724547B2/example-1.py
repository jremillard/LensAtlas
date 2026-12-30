"""Camera lens, 4 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6365, -1.5092, -10.942, 186.24, -1475.6),
    2: (-9.0362, -7.7547, 72.177, -254.81, 914.76),
    6: (-2.8329, -5.1685, 9.8121, -31.364, -867.43),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.9178, 0.18816, 1.9068),  # 1
    (-0.502, 0.18946, None),
    (-0.4312, 0.08624, 1.84666),
    (0.8332, 0.00928, None),
    (1.4917, 0.32928, 1.75512),  # 5
    (-0.4, 1.14785, None),
    (0.0, 0.0784, 1.5168),
    (0.0, 0.0002498112, None),  # 8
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
