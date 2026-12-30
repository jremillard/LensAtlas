"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.93299, -5.21374e-06, -1.12467e-09, -4.6773e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.2302, 3.5, 1.623),  # 1
    (41.0896, 15.9878, None),
    (84.6628, 2.6, 1.6584),
    (31.6285, 8.753, None),
    (41.3329, 3.5, 1.5305),  # 5
    (18.0126, 99.0, None),
    (134.39, 4.4316, 1.7859),
    (-178.52, 12.1133, None),
    (39.6894, 3.5603, 1.713),
    (93.6416, 21.5511, None),  # 10
    (0.0, 0.8331, None),
    (-184.376, 1.0, 1.8061),
    (27.242, 0.4, None),
    (39.9182, 2.4054, 1.4875),
    (-73.9432, 24.6519, None),  # 15
    (151.319, 1.2, 1.8061),
    (26.0306, 8.0447, 1.4875),
    (-48.9676, 0.2, None),
    (34.1181, 8.4513, 1.497),
    (-48.5971, 4.8284, None),  # 20
    (0.0, 24.0, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 24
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
