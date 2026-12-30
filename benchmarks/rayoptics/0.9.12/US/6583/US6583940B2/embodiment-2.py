"""Projection lens, 9 elements, 10.6 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.8, -1.0852e-05, -1.5264e-08, -2.319e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (121.131, 3.3, 1.497),  # 1
    (22.354, 6.6, None),
    (31.402, 4.4, 1.493),
    (17.982, 45.3, None),
    (0.0, 0.0, None),  # 5
    (26.817, 2.3, 1.618),
    (13.161, 2.0, None),
    (16.406, 3.2, 1.7552),
    (8954.958, 2.0, None),
    (0.0, 5.0, None),  # 10
    (0.0, 1.1, None),
    (-25.41, 2.3, 1.7552),
    (19.294, 6.5, 1.618),
    (-20.547, 0.67, None),
    (186.679, 1.7, 1.6815),  # 15
    (24.261, 3.5, None),
    (120.686, 4.8, 1.4931),
    (-29.273, 0.3, None),
    (29.605, 6.8, 1.4931),
    (-42.262, 3.0, None),  # 20
    (0.0, 24.0, 1.5168),
    (0.0, 3.2, None),
    (0.0, 2.75, 1.47069),
    (0.0, 2.104133, None),  # 24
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
