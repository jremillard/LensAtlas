"""Camera lens, 6 elements, 35.3 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    13: (0.0, -0.0001866, 2.179e-05, -3.875e-07, 8.474e-09, -5.425e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.47, 2.83, 1.804),  # 1
    (-190.26, 0.69, None),
    (-36.3, 1.45, 1.62588),
    (22.67, 2.1, None),
    (-27.71, 2.34, 1.7725),  # 5
    (-18.98, 1.77, None),
    (0.0, 3.52, None),
    (24.47, 2.4, 1.834),
    (-55.16, 1.17, None),
    (-23.66, 1.47, 1.72825),  # 10
    (29.58, 2.15, None),
    (-21.43, 3.39, 1.7725),
    (-13.83, 25.30148, None),  # 13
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_front"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
