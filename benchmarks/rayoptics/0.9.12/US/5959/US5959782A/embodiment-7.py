"""Wide-field microscope eyepiece with its imaging lens, 21.729 mm, 80 degrees. RayOptics 0.9.12.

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
    13: (0.0, -4.6022e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (95.6023, 5.0, 1.51633),  # 1
    (-76.6162, 2.5, 1.6398),
    (-316.2649, 61.207, None),
    (0.0, 59.0, 1.56883),
    (0.0, 1.0, None),  # 5
    (0.0, 62.0, 1.56883),
    (0.0, 1.35, None),
    (40.0728, 4.8058, 1.78472),
    (-247.145, 2.5, 1.6516),
    (23.9583, 31.4509, None),  # 10
    (-23.9123, 6.0, 1.7725),
    (-24.178, 0.5, None),
    (-1024.5037, 6.0, 1.52542),
    (-50.6901, 0.5, None),
    (37.7798, 3.0, 1.76182),  # 15
    (23.0, 13.0, 1.60311),
    (-7274.6882, 0.5, None),
    (28.8221, 8.0, 1.7725),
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
