"""Wide-angle lens, 3 elements, 0.273 mm, f/3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.014  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.32836, -15.5438, -14.1717, -163.171, 617.353, 11025.6),
    3: (0.0, 16.4151, 14.6452, -338.912, -5858.73, -186339.0, -4656760.0),
    4: (-17.5374, 14.1791, -67.4238, -130.252, -182.588, 48922.8, 1251340.0),
    5: (-12.8678, -9.41961, 72.0759, 165.486, -28438.3, -579999.0, 100497000.0),
    7: (2.3672, -12.6715, 617.218, 252732.0, 17337700.0, 82703400.0, -215756000000.0),
    8: (-0.9986, 1.52868, -72.1124, 7039.14, 245533.0, 7791510.0, 292319000.0),
    9: (6.6857, 5.81604, -23.4589, -111.135, -1299.76, -15822.2, -268141.0),
    10: (20.0, -3.97802, -20.6706, -25.3867, 287.569, -1949.59, -183457.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (0.0, 0.141, 1.5311),
    (0.0, 0.043, None),
    (-0.37496, 0.177, 1.6349),
    (-0.30569, 0.085, None),  # 5
    (0.0, 0.071, None),
    (-0.48652, 0.181, 1.5311),
    (-0.16989, 0.1, None),
    (0.83415, 0.162, 1.5311),
    (-3.99663, 0.12511, None),  # 10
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
