"""Viewfinder with real image. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.00074, -1.2268e-06),
    6: (0.0, -9.1e-05, -9.69e-07),
    8: (0.0, -0.0001408, -1.359e-06),
    11: (0.0, 0.0001408, 1.359e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.466, 4.0, 1.49176),  # 1
    (-9.545, 45.98, None),
    (18.2, 3.5, 1.6968),
    (-9.164, 1.6, 1.76182),
    (-32.17, 2.46, None),  # 5
    (9.02, 3.0, 1.49176),
    (8.0, 36.16, None),
    (-18.723, 3.5, 1.49176),
    (-8.747, 0.5, None),
    (8.747, 3.5, 1.49176),  # 10
    (18.723, 18.36, None),
    (0.0, 0.0, None),  # 12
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
out["f_II"] = focal_length(build(ROWS[2:7], first=3))
print(json.dumps(out))
