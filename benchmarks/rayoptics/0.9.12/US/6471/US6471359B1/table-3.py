"""Wide projection lens for a flat television, 12.172 mm, field 76.2 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.61  # no value depends on it
DISTANCE = 560.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.300474, 3.93322e-07, -1.29511e-10, -7.61463e-15, -1.16965e-18),
    2: (-9.289157, -5.59233e-07, 8.98122e-11, -1.72015e-14, -1.67674e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (185.85848, 7.8, 1.492),  # 1
    (97.40266, 4.6, None),
    (405.91275, 3.2, 1.755199),
    (87.34872, 21.727393, 1.516798),
    (-224.08248, 6.693089, None),  # 5
    (46.98371, 2.6, 1.744002),
    (18.29422, 13.165295, None),
    (-28.05156, 1.8, 1.744002),
    (28.05156, 10.6, 1.603419),
    (-78.48956, 9.790251, None),  # 10
    (105.5512, 7.2, 1.698944),
    (-105.5512, 52.831551, None),
    (0.0, 13.408848, None),
    (-152.257, 2.8, 1.716998),
    (17.49745, 9.494726, 1.755199),  # 15
    (-68.96429, 4.537513, None),
    (108.45527, 8.647337, 1.487489),
    (-19.79304, 2.2, 1.755198),
    (33.97477, 8.717297, 1.487489),
    (-60.44431, 0.4, None),  # 20
    (66.78502, 9.401764, 1.60311),
    (-42.17616, 14.0, None),
    (0.0, 1.0, 1.516798),
    (0.0, 1.5, None),
    (0.0, 28.8, 1.647689),  # 25
    (0.0, 25.9, 1.846662),
    (0.0, 0.7, 1.516798),
    (0.0, 2.484934, None),
    (0.0, 1.1, 1.516798),
    (0.0, 0.0, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
