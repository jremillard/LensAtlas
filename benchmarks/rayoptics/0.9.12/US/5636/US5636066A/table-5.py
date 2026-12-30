"""Lithography lens for 193 nm with three concave mirrors, same size, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 15.5  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (125.97, 18.5, 1.561),  # 1
    (138.88, 1.0, None),
    (425.68, 19.0, 1.561),
    (-190.98, 7.0, None),
    (-69.1, 7.0, 1.561),  # 5
    (-55.19, 0.1, None),
    (310.82, 31.0, 1.561),
    (327.82, 1188.0, None),
    (-1189.91, -1148.7, "mirror"),
    (206.41, -53.0, 1.561),  # 10
    (137.56, -191.0, None),
    (277.08, 191.0, "mirror"),
    (137.56, 53.0, 1.561),
    (206.41, 1148.7, None),
    (-1189.91, -1188.0, "mirror"),  # 15
    (327.82, -31.0, 1.561),
    (310.82, -0.1, None),
    (-55.19, -7.0, 1.561),
    (-69.1, -7.0, None),
    (-190.98, -19.0, 1.561),  # 20
    (425.68, -1.0, None),
    (138.88, -18.5, 1.561),
    (125.97, -15.4, None),  # 23
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
