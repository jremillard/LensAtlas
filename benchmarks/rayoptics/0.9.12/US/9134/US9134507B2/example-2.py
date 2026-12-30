"""Camera lens, 6 elements, 18.34 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.79018, 0.000147147, -1.66166e-06, 1.5922e-07, -3.48523e-09),
    12: (-2.38795, 0.000175179, 4.15425e-06, 1.26254e-07, -7.3691e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-36.757, 0.8, 1.48749),  # 1
    (14.461, 1.79, None),
    (-19.505, 0.8, 1.84666),
    (-45.354, 0.2, None),
    (16.326, 2.54, 1.7725),  # 5
    (-22.028, 1.52, None),
    (0.0, 1.0, None),
    (13.757, 2.89, 1.83481),
    (-8.979, 1.65, 1.68893),
    (13.233, 1.86, None),  # 10
    (-12.445, 1.2, 1.83441),
    (-13.926, 12.441, None),
    (0.0, 1.4, 1.5168),
    (0.0, 0.499909, None),  # 14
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
