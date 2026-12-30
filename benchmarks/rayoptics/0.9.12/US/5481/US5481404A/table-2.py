"""Zoom lens with a converter lens near the diaphragm, 30 mm f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-309.392, 6.69003e-05, -1.54947e-06, -3.78515e-07, 1.75584e-08),
    12: (78.388, 0.000102329, -7.14835e-06, 3.64454e-08, 4.87204e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.281, 2.38, 1.56732),  # 1
    (59.527, 1.47, None),
    (-22.688, 2.99, 1.835),
    (10.85, 9.0, 1.63854),
    (-27.173, 0.1, None),  # 5
    (31.164, 3.83, 1.48749),
    (-21.004, 1.0, None),
    (0.0, 1.0, None),
    (77.291, 3.0, 1.497),
    (-31.18, 0.17, None),  # 10
    (-92.441, 1.54, 1.69493),
    (69.761, 7.33, None),
    (-35.612, 2.85, 1.58144),
    (-15.663, 2.7, None),
    (-14.677, 1.5, 1.7725),  # 15
    (-88.065, 3.31, None),
    (-13.779, 1.5, 1.48749),
    (-35.118, 4.517112, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
