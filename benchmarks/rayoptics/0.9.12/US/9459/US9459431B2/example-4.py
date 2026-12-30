"""Wide-angle lens, 4 elements, 2.143 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.9419, -0.0024, -0.00099, 0.000266, -1.72e-05, 3.21e-07),
    2: (-0.83341, -0.11497, -0.0583, 0.083155, -0.03196, 0.0045),
    3: (2.898637, -0.08031, -0.09174, 0.343568, -0.3077, -5.43e-08),
    5: (-10.8189, -1.00824, 1.112719, -0.46846, 0.035767, -4.63e-09),
    6: (-8.5851, -0.16071, -0.03623, 0.085141, -0.02716, 0.00121),
    7: (-0.0394, -0.02758, -0.03682, 0.017381, -0.00307, 0.000151),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7029, 0.8, 1.53048),  # 1
    (1.3, 0.8381, None),
    (3.0477, 0.8, 1.53048),
    (0.0, 1.1191, 1.53048),
    (-10.0905, 0.2, None),  # 5
    (1.1157, 0.8, 1.632),
    (2.5697, 1.4996, None),  # 7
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
