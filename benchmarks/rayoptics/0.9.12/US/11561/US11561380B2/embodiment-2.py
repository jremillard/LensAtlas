"""Fisheye lens for a camera, 0.913 mm, f/2, 212 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.0179452, -0.00336621, 0.000278528, -1.42651e-05, 1.6259e-07, -2.47672e-08),
    4: (-0.03581, -0.0140813, 0.0402374, -0.03366, 0.0137146, -0.00223352, -0.000221899),
    5: (0.0, -0.0310973, 0.0144718, -5.68787e-05, -0.000439605, 0.000666143, 5.48408e-05),
    6: (0.0, 0.0131783, 0.0213002, -0.020033, 0.0121411, -0.00319024, 0.00033904),
    10: (0.0, 0.0116057, -0.0117378, -0.00507309, 0.00473064, -8.45829e-05, -0.000373174),
    11: (-0.62331, 0.218008, -0.211743, 0.0727627, -0.00131281, 0.00165751, -0.00359862),
    12: (-11.3772, -0.0670142, 0.0501093, -0.0152055, 0.00203886, 0.000164055, -3.72385e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.29, 1.3, 1.876),  # 1
    (2.96, 1.767, None),
    (182.59, 0.6, 1.546),
    (1.452, 1.589, None),
    (-7.546, 1.09, 1.641),  # 5
    (-2.049, 0.434, None),
    (0.0, 0.06, None),
    (12.69, 1.24, 1.7),
    (-2.45, 0.19, None),
    (-13.688, 0.5, 1.641),  # 10
    (1.056, 2.062, 1.546),
    (-2.172, 0.1, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.748, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 0.07, None),  # 16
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
out["fL1"] = None  # this program cannot calculate it
out["fL12"] = None  # this program cannot calculate it
out["fL56"] = None  # this program cannot calculate it
out["fR"] = None  # this program cannot calculate it
print(json.dumps(out))
