"""Wide endoscope objective F/2.581 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0092329, -0.00022743),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.3716, 0.7992, 1.883),  # 1
    (17.982, 0.0999, None),
    (12.0112, 0.6993, 1.49109),
    (4.995, 0.3996, 1.8061),
    (2.4975, 0.7992, None),  # 5
    (19.2639, 0.3996, 1.883),
    (1.9643, 2.3429, None),
    (15.5038, 0.5455, 1.7859),
    (-84.2272, 0.5669, None),
    (-1.92, 1.0992, 1.8061),  # 10
    (-2.3493, 0.3497, None),
    (0.0, 0.0599, None),
    (-6.954, 1.2987, 1.58913),
    (-1.2947, 1.2488, 1.66998),
    (-4.5475, 1.6164, None),  # 15
    (42.7682, 1.1489, 1.8061),
    (-5.2288, 0.1499, None),
    (4.2498, 1.8981, 1.60311),
    (-4.2498, 0.5994, 1.80518),
    (7.0619, 2.4895, None),  # 20
    (0.0, 0.6993, 1.56384),
    (0.0, 0.08419248, None),  # 22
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
