"""Rigid endoscope: objective and relay lenses, 27 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.20175, -0.0065172),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2305, 1.769),  # 1
    (0.0, 0.1153, None),
    (2.1028, 0.2882, 1.8061),
    (0.4496, 0.2305, None),
    (0.0, 0.7927, 1.8061),  # 5
    (0.0, 2.2045, 1.8061),
    (-1.2922, 0.1729, None),
    (2.8519, 1.0663, 1.60311),
    (-1.0767, 0.2305, 1.84666),
    (-3.0726, 0.2882, None),  # 10
    (-0.9798, 0.3458, 1.84666),
    (-9.2888, 0.1556, None),
    (2.6974, 0.6282, 1.6516),
    (-2.6974, 2.5533, None),
    (6.883, 14.9914, 1.62004),  # 15
    (0.0, 1.4525, None),
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),
    (0.0, 14.9914, 1.62004),  # 20
    (-6.883, 2.3055, None),
    (6.883, 14.9914, 1.62004),
    (0.0, 1.4525, None),
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),  # 25
    (-9.4871, 0.6801, None),
    (0.0, 14.9914, 1.62004),
    (-6.883, 2.3055, None),
    (6.883, 14.9914, 1.62004),
    (0.0, 1.4525, None),  # 30
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),
    (0.0, 14.9914, 1.62004),
    (-6.883, 2.3055, None),  # 35
    (6.883, 14.9914, 1.62004),
    (0.0, 1.4525, None),
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),  # 40
    (0.0, 14.9914, 1.62004),
    (-6.883, 2.3055, None),
    (6.883, 14.9914, 1.62004),
    (0.0, 1.4525, None),
    (4.634, 0.928, 1.8061),  # 45
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),
    (0.0, 14.415, 1.62004),
    (0.0, 0.5764, 1.62004),
    (-18.264, 0.892058, None),  # 50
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
