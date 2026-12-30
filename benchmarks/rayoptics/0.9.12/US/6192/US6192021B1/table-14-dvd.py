"""Optical pickup with two lenses, set for a DVD, 635 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 3
EPD = 0.17  # no value depends on it
DISTANCE = 15.154  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.70672, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.081, 0.0067031, -0.0042797, 0.023602, -0.0076855, 0.0, 4.8711e-05, 0.0, 0.00046208),
    5: (-11.225, 0.0080457, -0.0078604, 0.053359, -0.041948, 0.0, 0.013052, 0.0, -0.0024357),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (117.284, 1.4, 1.5383),  # 1
    (-9.257, 6.0, None),
    (0.0, 0.0, None),
    (1.638, 1.7, 1.5383),
    (-6.793, 1.3, None),  # 5
    (0.0, 0.6, 1.58),
    (0.0, 0.0, None),  # 7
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["mag"] = magnification(lens)
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
