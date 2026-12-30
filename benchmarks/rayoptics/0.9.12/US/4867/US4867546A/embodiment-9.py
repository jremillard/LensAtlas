"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (0.0, -0.011242),
    13: (0.0, -0.054135),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.3333, 0.7333, 1.49109),  # 1
    (3.6471, 1.073, None),
    (2240.3652, 2.1988, 1.788),
    (1.2225, 1.0494, None),
    (0.0, 0.1241, None),  # 5
    (-77.6317, 1.238, 1.58913),
    (-1.9899, 0.7377, None),
    (-6.0607, 1.3244, 1.58913),
    (-2.7972, 0.1333, None),
    (4.3283, 2.1067, 1.618),  # 10
    (-2.22, 0.4667, 1.84666),
    (-16.4147, 0.9325, None),
    (2.0725, 1.9851, 1.49109),
    (0.0, -0.04697874, None),  # 14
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
