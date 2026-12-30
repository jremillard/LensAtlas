"""Miniature camera lens, 4 elements, 3.91 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.82162, 0.301987, -0.189694, -0.108638, 0.33361, -0.282679, -0.457314, 0.173626),
    2: (1.0, -0.00712175, 0.0366098, -0.599575, 1.86575, -3.76555, 2.8306, -1.37294e-09),
    4: (0.0, 0.161443, -0.07217, 0.683675, -2.70255, 5.5866, -4.36921, -0.000714981),
    5: (-10.0, 0.258789, 0.0209294, 0.405638, -0.581867, 1.63902, -0.857245, 0.000123986),
    6: (-0.372766, -0.127306, -0.451498, 0.755067, 0.599779, -0.624047, 0.908742, -2.18203e-05),
    7: (-0.702416, -0.0543513, 0.0402235, -0.430012, 0.866152, -0.148049, -0.04986, -0.134079),
    8: (1.0, -0.115041, 0.0344071, 0.00755486, -0.00605383, 0.00122439, -8.50716e-05, 0.0),
    9: (-0.679071, -0.157283, 0.0640563, -0.0242831, 0.00633428, -0.000929182, 5.69282e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.22445, 0.495, 1.544),  # 1
    (-20.685, 0.007, None),
    (0.0, 0.036, None),
    (-11.2966, 0.25, 1.64),
    (3.3371, 0.544, None),  # 5
    (-0.99569, 0.423, 1.544),
    (-0.91528, 0.804, None),
    (-50.0, 0.473, 1.535),
    (3.0376, 0.6, None),
    (0.0, 0.2, 1.516),  # 10
    (0.0, 0.428, None),  # 11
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
