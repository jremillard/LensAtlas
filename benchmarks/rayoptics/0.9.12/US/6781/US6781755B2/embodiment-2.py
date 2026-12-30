"""Telescope, 9 elements, angular magnification 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A6
    13: (-16.0, -2e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (61.853, 7.81, 1.51633),  # 1
    (1794.447, 0.5, None),
    (76.02, 3.8, 1.51633),
    (95.094, 22.86, None),
    (-226.765, 6.87, 1.6668),  # 5
    (48.596, 28.0, None),
    (86.364, 4.6, 1.7725),
    (-910.808, 50.21, None),
    (0.0, 44.5, 1.56883),
    (0.0, 2.0, None),  # 10
    (0.0, 40.5, 1.56883),
    (0.0, 39.25, None),
    (39.0, 4.5, 1.49176),
    (-53.0, 1.5, None),
    (22.0, 7.5, 1.58913),  # 15
    (-16.5, 1.7, 1.74077),
    (-42.0, 0.0, None),  # 17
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_obj"] = focal_length(build(ROWS[0:8], first=1))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
