"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.019076, 8.002e-06, -6.17111e-08, 9.31325e-11, -1.3831e-12),
    8: (11.504993, -1.5066e-06, -1.663e-08, -1.15246e-10, 9.6347e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.151, 5.999, 1.72916),  # 1
    (122.201, 2.059, 1.78472),
    (43.545, 0.1, None),
    (13.125, 3.038, 1.84666),
    (9.516, 10.276, None),  # 5
    (-10.185, 3.109, 1.74077),
    (-14.788, 0.1, None),
    (-117.284, 1.0, 1.68893),
    (90.416, 5.773, 1.72916),
    (-19.473, 29.285, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.006856556, None),  # 12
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
