"""Telecentric projector lens with prism, 16.7 mm F/3, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -4.4192e-06, -1.2036e-08, -9.9053e-13),
    5: (0.0, -5.291e-06, 5.324e-09, -4.9495e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (199.53, 3.1, 1.5168),  # 1
    (26.454, 8.3, None),
    (36.771, 4.4, 1.493),
    (19.034, 47.0, None),
    (63.951, 3.0, 1.80358),  # 5
    (-161.322, 0.2, None),
    (0.0, 16.3, None),
    (-802.787, 2.2, 1.6815),
    (36.592, 2.4, None),
    (41.287, 6.3, 1.4931),  # 10
    (-35.859, 0.3, None),
    (-261.502, 2.4, 1.6815),
    (38.369, 2.4, None),
    (41.327, 7.2, 1.4931),
    (-41.327, 0.3, None),  # 15
    (242.124, 2.8, 1.6815),
    (32.204, 4.9, None),
    (84.571, 5.5, 1.4931),
    (-75.196, 0.3, None),
    (40.282, 7.0, 1.4931),  # 20
    (-156.717, 11.3, None),
    (0.0, 32.0, 1.5168),
    (0.0, 0.8295965, None),  # 23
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
out["f_12"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
