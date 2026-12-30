"""Wide endoscope objective F/2.543 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0022454, 0.00015533),
    4: (0.0, 0.0095012, -0.0026639),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.1379, 0.7082, 1.883),  # 1
    (2.8682, 0.9443, None),
    (7.7708, 0.661, 1.49109),
    (2.4614, 1.1331, None),
    (9.4429, 0.9443, 1.80518),  # 5
    (-9.4429, 0.3777, 1.7725),
    (7.1863, 2.644, None),
    (-1.2695, 0.9443, 1.8061),
    (-1.6981, 0.3305, None),
    (0.0, 0.0567, None),  # 10
    (-6.5732, 1.2276, 1.58913),
    (-1.2238, 1.1804, 1.66998),
    (-4.2984, 1.5279, None),
    (40.4259, 1.0859, 1.8061),
    (-4.9424, 0.1416, None),  # 15
    (4.017, 1.7941, 1.60311),
    (-4.017, 0.5666, 1.80518),
    (6.6752, 2.3532, None),
    (0.0, 0.661, 1.56384),
    (0.0, -0.07218936, None),  # 20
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
