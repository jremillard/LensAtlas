"""Wide-angle lens, 7 elements, 2.2 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    5: (0.157622, 0.006202, -0.00026),
    6: (0.0, 0.0127, 0.000346),
    7: (0.0, -0.00517, 0.0),
    8: (0.0, 0.000124, 0.0),
    10: (15.0, 0.009688, -0.00138),
    11: (-1.44397, -0.00285, 0.000269),
    12: (-4.84012, 0.003132, -0.00027),
    13: (0.225957, -0.01954, 0.004597),
    14: (0.905192, 0.00075, 0.00019),
    15: (61.64189, 0.018517, -0.00326),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.0632, 1.26, 1.7725),  # 1
    (3.17, 2.2102, None),
    (-73.9693, 0.7, 1.6204),
    (2.9163, 0.5551, None),
    (4.3464, 2.0, 1.632),  # 5
    (-32.2432, 0.2, None),
    (-21.4317, 0.8, 1.632),
    (11.6389, 0.2008, None),
    (0.0, 0.2, None),
    (9.855, 2.6, 1.4971),  # 10
    (-3.1499, 0.11, None),
    (4.721, 3.0489, 1.5311),
    (-4.65, 0.1, None),
    (-4.25, 0.95, 1.632),
    (-32.2039, 1.1415, None),  # 15
    (0.0, 0.8, 1.5167),
    (0.0, 1.4878, None),  # 17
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
