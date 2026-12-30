"""Camera lens, 12 elements, 74.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -3.75e-06, 3.704e-10, -5.545e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-755.31, 7.8, 1.51635),
    (74.452, 11.0, None),
    (-446.68, 4.5, 1.51682),
    (68.786, 15.1, 1.62017),  # 5
    (-403.88, 5.76, None),
    (103.66, 14.0, 1.43876),
    (-233.75, 5.41, None),
    (67.803, 12.9, 1.49702),
    (453.16, 16.753, None),  # 10
    (70.795, 11.85, 1.71705),
    (-202.42, 11.5, 1.65416),
    (81.752, 6.413, None),
    (0.0, 2.67, None),
    (-260.53296, 3.6, 1.71743),  # 15
    (37.047, 8.9, None),
    (-35.227, 3.6, 1.61664),
    (52.708, 10.2, 1.78805),
    (-53.088, 0.2, None),
    (-202.42, 5.7, 1.81605),  # 20
    (-63.096, 0.2, None),
    (50.119, 7.0, 1.49702),
    (1295.7, 36.153, None),
    (0.0, -0.003673, None),  # 24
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
