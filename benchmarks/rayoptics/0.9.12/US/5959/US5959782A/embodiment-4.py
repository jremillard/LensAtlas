"""Wide-field microscope eyepiece with its imaging lens, 22.823 mm, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 6.2622e-06, -1.0587e-08, 1.2588e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (114.134, 10.2575, 1.51633),  # 1
    (-76.513, 3.5274, 1.62004),
    (-267.367, 20.635, None),
    (0.0, 76.57, 1.56883),
    (0.0, 1.0, None),  # 5
    (0.0, 110.748, 1.56883),
    (0.0, 1.5, None),
    (107.3321, 8.9831, 1.80518),
    (-174.3596, 7.4081, 1.51633),
    (25.8883, 21.8039, None),  # 10
    (0.0, 10.6825, None),
    (-1500.0, 13.6501, 1.49241),
    (-29.7469, 0.5, None),
    (202.6314, 16.8972, 1.60311),
    (-28.4542, 4.6652, 1.76182),  # 15
    (-64.5619, 0.5, None),
    (30.874, 10.04, 1.7725),
    (101.004, 17.5, None),
    (0.0, 0.0, None),  # 19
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
out["f_eyepiece"] = focal_length(build(ROWS[7:18], first=8))
out["f_rear"] = focal_length(build(ROWS[10:18], first=11))
print(json.dumps(out))
