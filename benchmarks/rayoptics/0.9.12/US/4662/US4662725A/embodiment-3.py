"""Wide endoscope objective F/2.531 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (-2.0, 0.013075),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6186, 1.49109),  # 1
    (1.6347, 0.8247, None),
    (5.4807, 0.5155, 1.883),
    (2.6388, 1.9166, None),
    (0.0, 0.5155, 1.7859),  # 5
    (0.0, 0.5826, None),
    (-1.5709, 1.134, 1.8061),
    (-1.9679, 0.0014, None),
    (0.0, 0.0617, None),
    (-7.1548, 1.3362, 1.58913),  # 10
    (-1.3321, 1.2848, 1.66998),
    (-4.6787, 1.663, None),
    (44.0027, 1.182, 1.8061),
    (-5.3797, 0.1542, None),
    (4.3724, 1.9529, 1.60311),  # 15
    (-4.3724, 0.6167, 1.80518),
    (7.2658, 2.5614, None),
    (0.0, 0.7195, 1.56384),
    (0.0, 0.09835375, None),  # 19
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
