"""Rigid endoscope: objective and relay lenses, 19 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.22613, -0.16693),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0885, 1.769),  # 1
    (0.0, 0.059, None),
    (4.8865, 0.3835, 1.78472),
    (0.0, 0.118, 1.58144),
    (0.354, 0.236, None),  # 5
    (0.0, 0.7563, 1.8061),
    (0.0, 2.0048, 1.8061),
    (-1.2746, 0.0885, None),
    (2.446, 0.885, 1.60311),
    (-0.931, 0.295, 1.84666),  # 10
    (-4.0838, 0.8348, None),
    (-0.8024, 0.295, 1.58144),
    (0.0, 0.6785, 1.60311),
    (-1.1749, 2.0649, None),
    (5.5838, 12.8909, 1.62004),  # 15
    (0.0, 0.7611, None),
    (4.1673, 0.295, 1.8061),
    (1.9038, 0.885, 1.6516),
    (-7.4569, 0.531, None),
    (0.0, 12.8909, 1.62004),  # 20
    (-5.5838, 2.3599, None),
    (5.5838, 12.8909, 1.62004),
    (0.0, 0.7611, None),
    (4.1673, 0.295, 1.8061),
    (1.9038, 0.885, 1.6516),  # 25
    (-7.4569, 0.531, None),
    (0.0, 12.8909, 1.62004),
    (-5.5838, 2.3599, None),
    (5.5838, 12.8909, 1.62004),
    (0.0, 0.7611, None),  # 30
    (4.1673, 0.295, 1.8061),
    (1.9038, 0.885, 1.6516),
    (-7.4569, 0.531, None),
    (0.0, 12.8909, 1.62004),
    (-4.1673, 1.03232, None),  # 35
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
out["f_objective"] = focal_length(build(ROWS[0:14], first=1))
print(json.dumps(out))
