"""Camera lens for endoscopes, 5 elements, 18.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.94  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00043568, -7.4319e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.7725),  # 1
    (0.0, 9.8, 1.7725),
    (0.0, 1.0, 1.56384),
    (989.0, 1.0, None),
    (0.0, 1.0, None),  # 5
    (11.1474, 3.0, 1.72916),
    (0.0, 2.0, None),
    (-28.1387, 2.0, 1.7552),
    (5.0528, 1.7, None),
    (42.0446, 3.0, 1.762),  # 10
    (-34.699, 2.0653, None),
    (-86.4013, 3.0118, 1.72916),
    (-8.3636, 19.526, None),
    (0.0, -0.4783518, None),  # 14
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
out["f_front"] = focal_length(build(ROWS[5:11], first=6))
out["f_focus"] = focal_length(build(ROWS[11:13], first=12))
print(json.dumps(out))
