"""Projection television lens 116.5 mm f/1.0 with three plastic lenses and room for a mirror. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -1.316e-07, 8.734e-12, -2.91e-15, 1.959e-19),
    4: (-5.183, 3.056e-07, 6.813e-11, -4.657e-14, 8.216e-18),
    5: (-5.599, -6.24e-06, 1.576e-09, 3.861e-13, -4.809e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (201.04, 16.0, 1.492),  # 1
    (-6569.5, 114.0, None),
    (68.36, 32.5, 1.492),
    (-198.13, 57.58, None),
    (-43.66, 3.0, 1.492),  # 5
    (-5397.88, 0.2641114, None),  # 6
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
