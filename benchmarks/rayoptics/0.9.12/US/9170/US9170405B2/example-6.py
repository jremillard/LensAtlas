"""Camera lens, 5 elements, 28.114 mm, f/3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, 0.000173094199, -0.00045872439, -0.000450803947, 0.000631577806, -0.000389467668, 0.000112510035, -1.45680455e-05, 4.57454529e-07),
    6: (0.0, -5.51646389e-07, 0.000479779713, -0.000750858345, 0.000361911192, -7.03863703e-05, -2.43222343e-06, 2.66390237e-06, -2.72023725e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.1613, 0.76, 1.761821),  # 1
    (10.0, 2.1, 1.882997),
    (95.6598, 1.7, None),
    (0.0, 4.0, None),
    (-7.7107, 3.3, 1.6779),  # 5
    (-6.8653, 5.81, None),
    (-6.9822, 0.85, 1.805181),
    (-14.166, 1.4, None),
    (42.864, 3.7, 1.882997),
    (-93.2048, 1.7, None),  # 10
    (0.0, 2.8, 1.55),
    (0.0, 7.279914, None),  # 12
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
