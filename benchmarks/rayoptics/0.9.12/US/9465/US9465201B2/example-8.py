"""Camera lens, 6 elements, 9.938 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.1500054, -0.0003836086, 0.00084376147, -0.00051202252, -0.00068070386, 0.00094268729, -0.00047718358, 0.00011237317, -1.0497053e-05),
    4: (9.0287086, -0.001368488, 0.0027447888, -0.0014286606, -0.0010061391, 0.0014494234, -0.00067674757, 0.00014403702, -1.2100524e-05),
    8: (-6.8142099, -0.00014858321, 0.0017047379, -0.00072343319, -0.00026595167, 0.00090171619, -0.00057592198, 0.00015068459, -1.4497249e-05),
    9: (-1.0246565, -0.00058254017, 0.0021750344, -0.00052533781, -0.0014058839, 0.0015614806, -0.00066922167, 0.00013349091, -1.0322689e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.3262, 1.7, 1.48749),  # 1
    (5.9829, 1.82, None),
    (6.3432, 2.48, 1.8209),
    (-33.9182, 0.2, None),
    (0.0, 1.66, None),  # 5
    (-7.1695, 0.78, 2.0017),
    (16.3298, 0.98, None),
    (40.6295, 2.51, 1.694),
    (-8.992, 0.2, None),
    (10.2937, 2.47, 1.883),  # 10
    (-19.6962, 1.65, None),
    (-7.0512, 0.8, 1.56732),
    (-356.0912, 3.89, None),  # 13
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
