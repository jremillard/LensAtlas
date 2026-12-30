"""Wide-angle lens, 3 elements, 0.44 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.022  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.88843, -0.00625084, -0.229665, 0.229131, -0.0718359),
    2: (-0.957219, 3.27896, -33.718, 707.54, -2930.64),
    3: (-1.55089, 2.97762, 11.0426, 121.348, -1152.25),
    4: (-1.0, 7.14909, -1352.37, 169735.0, -7042110.0),
    6: (57.9795, -3.55947, -10.2957, 847.371, -5506.79),
    7: (-0.778663, -0.649789, 1.61031, -62.8308, -104.925),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.4303, 0.324, 1.544),  # 1
    (0.24458, 0.384, None),
    (0.44771, 0.475, 1.634),
    (1.4216, 0.011, None),
    (0.0, 0.092, None),  # 5
    (-4.171, 0.49, 1.514),
    (-0.33325, 0.12, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.12, None),
    (0.0, 0.4, 1.517),  # 10
    (0.0, 0.124, None),  # 11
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
