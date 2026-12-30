"""Compact digital camera lens, one glass and two plastic lenses, f = 4.2 mm, f/2.5, front lens of SK16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.06370215, -0.016150584, 0.039375843, -0.026321689),
    5: (-19.09159, 0.0, 0.0, 0.0, 0.0),
    6: (-4.613664, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.012203864, -0.0026530826, 0.00030428755, -4.7006906e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.28937e-05, None),  # 1
    (1.883689, 0.8158032, 1.62041),
    (3.045904, 0.6753982, None),
    (3.566412, 0.6999804, 1.4917),
    (2.083898, 0.4980362, None),  # 5
    (1.590613, 1.164754, 1.4917),
    (3.246891, 0.3960773, None),
    (0.0, 0.55, 1.523),
    (0.0, 0.5, None),  # 9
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
