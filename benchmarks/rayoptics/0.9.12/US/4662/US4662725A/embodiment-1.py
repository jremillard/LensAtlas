"""Wide endoscope objective F/2.544 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0070488, 0.00017289),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.1789, 0.7129, 1.883),  # 1
    (3.811, 0.5704, None),
    (16.0271, 0.6654, 1.49109),
    (2.2192, 1.1407, None),
    (9.506, 0.9506, 1.80518),  # 5
    (-9.5066, 0.3802, 1.7725),
    (4.3058, 2.6617, None),
    (-1.3401, 0.9506, 1.8061),
    (-1.73, 0.3327, None),
    (0.0, 0.057, None),  # 10
    (-6.6171, 1.2358, 1.58913),
    (-1.232, 1.1882, 1.66998),
    (-4.3271, 1.5381, None),
    (40.6961, 1.0932, 1.8061),
    (-4.9754, 0.1426, None),  # 15
    (4.0439, 1.8061, 1.60311),
    (-4.0439, 0.5704, 1.80518),
    (6.7198, 2.3698, None),
    (0.0, 0.6654, 1.56384),
    (0.0, -0.02389899, None),  # 20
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
