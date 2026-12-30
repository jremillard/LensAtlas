"""Small camera lens, 4 elements, 4.3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-272100.0, -0.067464, 0.011364),
    2: (2.33, -0.0061688, 0.0057802),
    4: (6.1445, 0.046994, -0.020949),
    5: (0.0, -0.018079, -0.044733),
    6: (-0.8496, 0.31949, -0.12238),
    7: (-0.84248, 0.073059, 0.025423),
    8: (-11.014, -0.0014291, 0.0),
    9: (-0.0, 0.0011536, -0.00041752),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-271.81, 0.66, 1.5256),  # 1
    (-5.1, 0.05, None),
    (0.0, 0.05, None),
    (3.28, 0.61, 1.5256),
    (-9.12, 0.99, None),  # 5
    (-0.57, 0.5, 1.5839),
    (-1.09, 0.05, None),
    (2.17, 2.0, 1.5256),
    (236.09, 1.55, None),  # 9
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
