"""Wide projection lens with light entering at the stop, 28 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.92441, 3.59196e-06, -3.01941e-09, 2.66352e-12, 3.13873e-15, -4.65878e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (57.1109, 3.0, 1.4914),  # 1
    (25.9317, 22.66, None),
    (-104.936, 3.0, 1.76241),
    (55.2563, 13.62, None),
    (27917.5984, 9.99, 1.68878),  # 5
    (-99.7675, 27.26, None),
    (157.4126, 10.9, 1.49576),
    (-104.6019, 33.1, None),
    (95.0227, 7.03, 1.48847),
    (-957.8819, 1.11, None),  # 10
    (0.0, 40.38, None),
    (420.0516, 4.94, 1.8335),
    (56.5979, 4.01, None),
    (138.5886, 8.49, 1.73521),
    (-103.2509, 14.31, None),  # 15
    (53.0391, 18.59, 1.4875),
    (-169.8101, 5.93, None),
    (0.0, 42.0, 1.5168),
    (0.0, 10.0, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
