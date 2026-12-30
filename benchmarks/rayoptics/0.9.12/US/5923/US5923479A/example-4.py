"""Wide-angle lens, 10 elements, 19.90392 mm, f/4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.0, -4.1789e-10, -4.0469e-13, 4.5702e-15, -7.4266e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.1428, 3.5002, 1.6935),  # 1
    (266.7137, 0.3009, None),
    (82.6252, 1.0, 1.651),
    (20.8409, 4.9601, None),
    (293.1384, 2.0056, 1.66672),  # 5
    (31.1213, 16.9947, None),
    (-242.3002, 2.0, 1.7495),
    (-38.6553, 19.4149, None),
    (0.0, 4.2566, None),
    (148.8077, 2.9991, 1.744),  # 10
    (20.2679, 1.7977, None),
    (24.3637, 4.5157, 1.76182),
    (43.4439, 2.5559, None),
    (1817.937, 4.2645, 1.51633),
    (-28.0245, 21.1765, None),  # 15
    (-105.3265, 2.0252, 1.69895),
    (44.0869, 0.3433, None),
    (46.2314, 10.0009, 1.48749),
    (-26.3979, 1.9937, None),
    (63.9817, 4.2885, 1.51742),  # 20
    (-173.5883, 1.9994, None),
    (1605000.0, 0.0, 1001.0),
    (0.0, 2.0, 1.694),
    (0.0, 1.5, None),
    (0.0, 18.5, 1.51633),  # 25
    (0.0, 1.0, None),
    (0.0, 50.5, 1.6968),
    (0.0, 1.4994, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:28], first=10))
print(json.dumps(out))
