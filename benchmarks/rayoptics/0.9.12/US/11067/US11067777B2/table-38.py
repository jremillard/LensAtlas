"""Miniature camera lens, 7 elements, 1.53 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.1745, -0.0063789, 0.00015045, 1.4213e-05, -1.1805e-06, -3.565e-08),
    2: (-0.4009, 0.012035, -0.00025635, 0.0027848, -0.00075484, 2.1724e-05),
    3: (-0.5211, -0.0059908, -0.0091088, 0.00037383, -0.0039659, 0.0),
    4: (99.0, -0.020379, -0.026846, -0.0045651, 0.0010251, 0.0),
    5: (78.3377, -0.016836, -0.040364, -0.025443, 0.0054934, 0.0),
    6: (81.2315, 0.012301, -0.019881, -0.025969, 0.0017722, 0.0),
    8: (0.0019, -0.00071609, 0.0037505, -0.0057594, 0.0036934, 0.0),
    9: (3.3953, -0.040445, 0.020714, 0.02338, -0.0068733, 0.0),
    10: (3.2821, -0.022683, 0.021567, 0.021964, -0.0053806, 0.0),
    11: (-99.0, 0.034756, 0.022651, 0.0049562, 0.00012608, 0.0),
    12: (5.2445, -0.028312, -0.0069522, 0.0017892, -0.00074743, 0.0),
    13: (3.9827, -0.029499, 0.005625, -0.00055859, -0.0012155, 0.0),
    14: (0.445, -0.033467, 0.0034902, -0.00096743, 0.0026331, 0.0),
    15: (75.1981, -0.026879, 0.0059465, 3.493e-06, -1.7788e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.3732, 0.23, 1.54),  # 1
    (1.3375, 2.6653, None),
    (3.7314, 0.4494, 1.55),
    (-13.6479, 0.139, None),
    (-9.7481, 0.2311, 1.67),  # 5
    (-98.9223, 0.03, None),
    (0.0, 0.03, None),
    (1.9757, 0.7516, 1.55),
    (-3.3591, 0.5191, None),
    (-2.7015, 0.23, 1.67),  # 10
    (-8.8471, 0.03, None),
    (3.6013, 0.7573, 1.54),
    (-3.1983, 0.5924, None),
    (-1.5786, 0.23, 1.67),
    (-15.0769, 0.315, None),  # 15
    (0.0, 0.0, None),
    (0.0, 0.3, None),  # 17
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
