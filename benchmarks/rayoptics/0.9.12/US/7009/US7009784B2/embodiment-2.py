"""Small camera lens, 4 elements, 4.9 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.00078982, -0.064843, -0.0066742, 0.0),
    2: (2.33, -0.061688, 0.0057802, 0.0),
    4: (7.8059, -0.047936, 0.0079572, 0.0),
    5: (0.0, -0.00078795, -0.018639, -0.0075368),
    6: (-0.92508, 0.23395, -0.064281, 0.0004906),
    7: (-1.0226, 0.082018, 0.016439, -0.00072317),
    8: (-12.345, 0.00067656, -3.67e-05, 0.0),
    9: (-0.0, 0.0014777, -0.00086051, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-300.0, 0.58, 1.5256),  # 1
    (-4.47, 0.05, None),
    (0.0, 0.18, None),
    (3.09, 0.73, 1.5256),
    (39.05, 0.79, None),  # 5
    (-0.71, 0.5, 1.5839),
    (-1.34, 0.07, None),
    (2.58, 2.0, 1.5256),
    (172.93, 2.13, None),  # 9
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
