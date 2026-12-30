"""Camera lens, 4 elements, 2.932 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.169, -0.0394, 0.0509, -0.0903),
    5: (-1.06, 0.227, 0.219, -0.414),
    6: (0.625, -0.0105, -0.0311, 0.00996),
    9: (-4100.0, 0.0802, -0.0636, 0.00691),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.132, 0.2, 1.58),  # 1
    (0.0, 0.273, 1.474),
    (0.0, 0.461, 1.474),
    (0.0, 0.02, 1.47),
    (1.306, 0.835, None),  # 5
    (3.298, 0.2, 1.58),
    (0.0, 0.5, 1.474),
    (0.0, 0.18, 1.58),
    (18.311, 0.719, None),
    (0.0, -6.8e-05, None),  # 10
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
