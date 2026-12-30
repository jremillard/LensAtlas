"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 9.7754e-07, 1.2012e-10, -3.4164e-15, -5.2452e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (156.0642, 11.2814, 1.618),  # 1
    (89.4227, 52.0924, None),
    (-466.0466, 13.8049, 1.48749),
    (-240.7466, 6.9012, None),
    (228.576, 17.9905, 1.80518),  # 5
    (0.0, 8.5576, 1.66998),
    (96.7506, 47.5796, None),
    (94.3638, 25.1225, 1.816),
    (-255.3891, 0.7329, None),
    (-12303.5912, 5.0454, 1.5927),  # 10
    (105.6125, 14.8167, None),
    (0.0, 13.9409, None),
    (-72.4298, 8.773, 1.504),
    (-119.3873, 10.0162, None),
    (-98.7983, 5.8771, 1.84666),  # 15
    (356.366, 25.243, 1.7725),
    (-94.6352, 0.3451, None),
    (23665.8076, 16.563, 1.7725),
    (-116.6842, 130.767608, None),  # 19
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
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
