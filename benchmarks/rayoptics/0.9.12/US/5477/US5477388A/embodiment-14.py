"""Wide-angle lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (-0.688, 3.4757e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (320.261, 9.804, 1.77279),  # 1
    (73.529, 63.331, None),
    (281.045, 25.393, 1.80411),
    (84.479, 103.555, 1.60342),
    (-92.924, 13.072, 1.6968),  # 5
    (-2241.584, 0.654, None),
    (220.832, 36.601, 1.60342),
    (-466.738, 13.072, None),
    (1289.284, 27.451, 1.60342),
    (-67.218, 15.686, 1.77279),  # 10
    (-280.933, 13.072, None),
    (-1293.096, 19.551, 1.57501),
    (-71.895, 9.804, 1.80518),
    (494.693, 9.15, None),
    (-236.968, 20.915, 1.58913),  # 15
    (-90.196, 0.654, None),
    (1669.346, 23.529, 1.56384),
    (-162.792, 248.439, None),  # 18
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
