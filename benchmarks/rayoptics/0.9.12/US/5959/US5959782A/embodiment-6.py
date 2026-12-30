"""Wide-field microscope eyepiece with its imaging lens, 21.576 mm, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    14: (0.0, 4.0895e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.1138, 5.0, 1.51633),  # 1
    (-76.8753, 2.5, 1.6398),
    (-296.5445, 61.365, None),
    (0.0, 59.0, 1.56883),
    (0.0, 1.0, None),  # 5
    (0.0, 62.0, 1.56883),
    (0.0, 1.35, None),
    (47.4956, 4.8058, 1.80518),
    (-494.1686, 2.5, 1.51633),
    (21.3667, 31.4509, None),  # 10
    (-42.0, 7.0, 1.7725),
    (-27.9589, 0.5, None),
    (-71.6099, 5.0, 1.49241),
    (-53.714, 0.5, None),
    (39.9442, 3.0, 1.76182),  # 15
    (22.469, 13.0, 1.60311),
    (-602.3443, 0.5, None),
    (26.5134, 8.0, 1.7725),
    (90.9036, 17.5, None),
    (0.0, 0.0, None),  # 20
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
out["f_eyepiece"] = focal_length(build(ROWS[7:19], first=8))
out["f_rear"] = focal_length(build(ROWS[10:19], first=11))
print(json.dumps(out))
