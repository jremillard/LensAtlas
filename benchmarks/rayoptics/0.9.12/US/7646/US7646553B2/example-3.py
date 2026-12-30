"""Miniature camera lens, 3 elements, 4.73 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.59811284, -0.00063877031, 0.0060714497, -0.0043697258, -0.0012439563),
    2: (1.3643114, -0.02410266, -0.0044416453, 0.016103239, -0.038091394),
    4: (0.2993511, 0.0020284143, -0.18728982, 0.053630465, -0.070586498),
    5: (-0.35779826, -0.0075436027, -0.013983007, -0.0056716493, 0.006578425),
    6: (-2.200152, -0.14629082, 0.036773375, -0.0035191642, 0.00010151373),
    7: (-6.7404663, -0.076611749, 0.013750076, -0.001961736, 0.00010401028),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.925, 0.863, 1.6691),  # 1
    (5.863, 0.215, None),
    (0.0, 0.867, None),
    (-1.757, 0.902, 1.5834),
    (-1.99, 0.24, None),  # 5
    (3.093, 0.758, 1.51742),
    (1.856, 0.75, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.353463, None),  # 9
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
