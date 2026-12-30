"""Camera lens, 6 elements, 2.897 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.288, -0.0453, 0.0212, -0.143),
    5: (2.82, 0.122, 0.114, 0.305),
    6: (4.87, -0.0536, 0.26, 1.53),
    9: (-0.00563, 0.224, 0.177, 0.546),
    10: (-1.4, 0.214, 0.00181, -0.0127),
    13: (-5.44, -0.0115, -0.0107, 0.00478),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.907, 0.202, 1.5071),  # 1
    (0.0, 0.135, 1.4874),
    (0.0, 0.32, 1.4874),
    (0.0, 0.08, 1.5071),
    (2.328, 0.25, None),  # 5
    (-1.384, 0.053, 1.5071),
    (0.0, 0.3, 1.4874),
    (0.0, 0.25, 1.5071),
    (-0.905, 0.594, None),
    (-0.902, 0.08, 1.5071),  # 10
    (0.0, 0.3, 1.4874),
    (0.0, 0.25, 1.5071),
    (-5.158, 0.355, None),
    (0.0, 0.013296, None),  # 14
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
