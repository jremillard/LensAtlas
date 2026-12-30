"""Endoscope objective, 7 elements, 1 mm, f/6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    3: (0.0, 0.19416),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1195, 1.769),  # 1
    (0.0, 0.0598, None),
    (7.6111, 0.3885, 1.78472),
    (0.0, 0.1195, 1.58144),
    (0.3752, 0.2391, None),  # 5
    (0.0, 0.7553, 1.8061),
    (0.0, 2.042, 1.8061),
    (-1.2914, 0.0897, None),
    (2.4782, 0.8966, 1.60311),
    (-0.9432, 0.2989, 1.84666),  # 10
    (-4.1375, 0.8458, None),
    (-0.8129, 0.2989, 1.58144),
    (0.0, 0.6874, 1.60311),
    (-1.1904, 0.874282, None),  # 14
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
