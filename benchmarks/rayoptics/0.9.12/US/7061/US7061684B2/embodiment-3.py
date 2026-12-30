"""Viewfinder eyepiece with prism, 3 elements, f = 19.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.96  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.3153, -0.00014567, -9.4906e-07, 4.5239e-08, -5.9779e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.1884, 26.9, 1.52542),  # 1
    (0.0, 1.72, None),
    (13.6618, 2.44, 1.49236),
    (-22.0085, 2.25, None),
    (46.4788, 1.2, 1.49236),  # 5
    (25.7993, -1017.62, None),  # 6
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
out["eyepiece"] = focal_length(build(ROWS[2:6], first=3))
out["angle"] = None  # this program cannot calculate it
out["diopter"] = None  # this program cannot calculate it
print(json.dumps(out))
