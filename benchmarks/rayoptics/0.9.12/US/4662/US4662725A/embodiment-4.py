"""Wide endoscope objective F/2.561 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (-1.0, -0.0013727, 0.00025809),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.014, 0.7515, 1.883),  # 1
    (3.9221, 0.8617, None),
    (5.511, 0.7014, 1.49109),
    (1.5917, 1.0521, None),
    (4.008, 1.1022, 1.80518),  # 5
    (-10018.998, 0.4008, 1.7725),
    (3.0749, 3.3019, None),
    (-1.4028, 1.002, 1.8061),
    (-1.8511, 0.3507, None),
    (0.0, 0.0601, None),  # 10
    (-6.9749, 1.3026, 1.58913),
    (-1.2986, 1.2525, 1.66998),
    (-4.5611, 1.6212, None),
    (42.8966, 1.1523, 1.8061),
    (-5.2445, 0.1503, None),  # 15
    (4.2625, 1.9038, 1.60311),
    (-4.2625, 0.6012, 1.80518),
    (7.0831, 2.497, None),
    (0.0, 0.7014, 1.56384),
    (0.0, 0.03561147, None),  # 20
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
