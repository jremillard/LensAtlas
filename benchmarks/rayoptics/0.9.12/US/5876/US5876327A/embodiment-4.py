"""Camera lens for endoscopes, 4 elements, 18.996 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00043568, -7.4319e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.05, 1.51633),  # 1
    (0.0, 9.8, 1.7725),
    (0.0, 1.0, 1.56384),
    (989.0, 0.95, None),
    (0.0, 1.0, None),  # 5
    (6.3668, 3.0, 1.72916),
    (-180.7528, 2.0, None),
    (-7.8316, 2.0, 1.7552),
    (5.1019, 4.5, None),
    (9.9451, 3.0, 1.762),  # 10
    (-17.2809, 2.33, None),
    (0.0, 3.08, 1.54814),
    (0.0, 0.05, None),
    (0.0, 1.6, 1.514),
    (0.0, 3.0, None),  # 15
    (0.0, 0.75, 1.51633),
    (0.0, 0.96, None),
    (0.0, -0.4802835, None),  # 18
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_front"] = focal_length(build(ROWS[5:9], first=6))
out["f_focus"] = focal_length(build(ROWS[9:11], first=10))
print(json.dumps(out))
