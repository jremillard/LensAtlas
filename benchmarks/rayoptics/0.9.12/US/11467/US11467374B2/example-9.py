"""Wide-angle lens, 7 elements, 1.158 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.0138021, 0.000716311, -2.14591e-05, 1.62117e-07, 0.0, 0.0, -8.38726e-07),
    4: (-1.01671, 0.0034321, -0.00328121, 1.33902e-06, 4.69957e-05, -1.23572e-05, 7.33385e-06, -8.38726e-07),
    5: (-16.9807, 0.0195728, -0.00313949, 0.000328661, 0.0, 0.0, 0.0, 3.54291e-06),
    6: (0.0, -0.00765546, 0.00974388, -0.00539896, 0.00127479, -1.08204e-16, 0.0, 3.54291e-06),
    8: (0.0, -0.00446275, -0.0137673, 0.0139554, -0.00457916, -4.3244e-05, -2.11347e-05, 3.54291e-06),
    9: (-0.634491, -0.0629874, 0.00584771, -0.00563145, 0.000293396, 8.41616e-05, 2.30042e-05, -1.57856e-05),
    10: (-0.634491, -0.0629874, 0.00584771, -0.00563145, 0.000293396, 8.41616e-05, 2.30042e-05, -1.57856e-05),
    11: (0.0, 0.000444012, -0.00314884, 0.00395695, -0.00109932, -2.32146e-05, 9.24499e-05, -1.37651e-05),
    12: (-0.559604, -0.00567007, -0.00042266, 0.000245212, -2.37156e-05, 6.195e-07, 0.0, 0.0),
    13: (0.0, 0.0150272, -0.00692155, 0.00101281, -4.67558e-05, -2.0118e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.2513, 0.8, 1.83481),  # 1
    (5.2202, 2.7694, None),
    (4.85, 0.75, 1.53345),
    (1.0109, 1.9091, None),
    (4.9036, 2.6707, 1.6397),  # 5
    (-14.2689, 0.5157, None),
    (0.0, 0.2335, None),
    (3.4274, 1.5, 1.82115),
    (1.1208, 0.005, 1.56732),
    (1.1208, 1.7741, 1.61881),  # 10
    (-3.6912, 0.1, None),
    (3.4424, 1.5051, 1.55332),
    (184.1616, 1.0583, None),
    (0.0, 0.75, 1.5168),
    (0.0, 0.125, None),  # 15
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
