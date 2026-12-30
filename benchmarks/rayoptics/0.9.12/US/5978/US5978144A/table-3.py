"""Binocular telescope with a one-piece plastic prism, table III. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    4: (7.0894579, 0.0),
    10: (0.0, -0.0003556337),
    13: (-1.6862355, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (45.8471, 5.0, 1.492),  # 1
    (-30.7459, 0.5, None),
    (-29.6481, 2.5, 1.59),
    (-113.5992, 28.833, None),
    (0.0, 16.0, None),  # 5
    (-4288.4306, 45.6, 1.492),
    (-94.0455, 2.5996, None),
    (0.0, 6.65, None),
    (0.0, 4.5001, 1.492),
    (-12.4266, 0.5, None),  # 10
    (-10.3558, 3.0, 1.567),
    (-21.8442, 0.5, None),
    (7.6874, 4.1336, 1.492),
    (0.0, 11.3, None),
    (0.0, 0.0, None),  # 15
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
out["f_objective"] = focal_length(build(ROWS[0:4], first=1))
print(json.dumps(out))
