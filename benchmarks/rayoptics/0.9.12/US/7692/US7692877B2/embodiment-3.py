"""Camera lens, 4 elements, 3.24 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.151822, 0.0540017, -0.0155531, 0.0, 0.0),
    5: (1.5087, -0.0164674, -0.0652002, 0.0606853, -0.0286821, 0.00211455),
    6: (-1.0, 0.151275, -0.146745, 0.0890555, -0.0282733, 0.00283729),
    7: (-0.695584, 0.133339, -0.028029, -0.00984134, 0.0101028, 0.0),
    8: (-9.74527, -0.0833799, 0.0181573, -0.0114746, 0.00367297, -0.000369999),
    9: (-3.64586, -0.0987783, 0.0355715, -0.0118544, 0.00230026, -0.000182793),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.8933, 0.83, 1.729),
    (0.0, 0.291, None),
    (-8.4027, 0.35, 1.583),
    (3.0523, 0.117, None),  # 5
    (100.0, 1.275, 1.544),
    (-1.03978, 0.07, None),
    (1.34265, 0.396, 1.583),
    (0.70556, 0.45, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.4, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.349, None),  # 13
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
