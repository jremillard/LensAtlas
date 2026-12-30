"""Camera lens, 9 elements, 18.3 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.583, 7.816e-05, 7.063e-07, 1.411e-08, -2.787e-10, 4.589e-12),
    16: (0.0, 8.436e-05, -1.864e-07, 1.048e-08, -9.852e-11, 3.891e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.9, 1.2, 1.5891),  # 1
    (9.52, 4.8, None),
    (-20.2, 0.8, 1.497),
    (0.0, 0.1, None),
    (24.32, 3.2, 1.883),  # 5
    (-19.09, 0.8, 1.8081),
    (-76.21, 2.2, None),
    (0.0, 4.4, None),
    (20.39, 4.3, 1.883),
    (-14.29, 0.8, 1.5955),  # 10
    (29.0, 3.4, None),
    (-13.24, 0.8, 1.8081),
    (46.53, 3.6, 1.883),
    (-23.6, 0.1, None),
    (-144.22, 2.1, 1.854),  # 15
    (-26.9, 12.8, None),
    (0.0, 2.5, 1.5168),
    (0.0, 0.412609, None),  # 18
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
