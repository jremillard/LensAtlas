"""Miniature camera lens, 6 elements, 3.848 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.49984, -0.010261876, 0.005098111, -0.013740345, 0.013330858, -0.009496032, 0.00336178, -0.000486928),
    2: (0.10441, -0.028674603, -0.002854909, 0.002509949, -0.002459392, -0.00965373, 0.006215008, -0.002419316),
    3: (-7.7076, 0.027797742, -0.045575133, -0.00472687, 0.033448458, -0.065646517, 0.030079517, -0.006414558),
    4: (25.193, -0.050928043, -0.033714863, -0.032421811, 0.053453198, -0.061540624, 0.024835103, -0.000808482),
    5: (0.0, -0.08675321, -0.04237568, -0.052924588, -0.004370682, 0.027123344, 0.003724902, -0.002124734),
    6: (0.0, -0.048174928, 0.044079592, -0.14293627, 0.14887612, -0.088240578, 0.02062285, 0.000817219),
    7: (3.9058, -0.030125471, 0.035067374, 0.067228619, -0.05684778, -0.011407328, 0.021832609, -0.004397619),
    8: (-0.27298, 0.009816941, -0.037764199, 0.054680601, -0.037467943, 0.015912994, -0.002504669, 0.000239654),
    9: (-7.1564, 0.015198649, -0.18961598, 0.36455536, -0.43534291, 0.30356217, -0.11059359, 0.015994556),
    10: (-3.4089, -0.155072, 0.24362361, -0.25718309, 0.17095068, -0.063912576, 0.0123, -0.000964),
    11: (-7.1288, -0.155072, 0.030404702, -0.002067267, -0.000267914, 1.32e-05, 7.2e-06, -6.69e-07),
    12: (-5.172, -0.11228313, 0.017094008, -0.002942219, 0.000304014, -1.69e-05, 4.41e-07, -8.47e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.975, 0.279, 1.5181),  # 1
    (2.182, 0.111, None),
    (2.364, 0.486, 1.514),
    (10.153, 0.309, None),
    (17.418, 0.235, 1.5608),  # 5
    (17.333, 0.254, None),
    (-3.061, 0.58, 1.7057),
    (-1.615, 0.079, None),
    (-1.512, 0.359, 1.6976),
    (-4.21, 0.221, None),  # 10
    (1.359, 0.822, 1.7099),
    (1.356, 0.746, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.73, None),  # 14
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
