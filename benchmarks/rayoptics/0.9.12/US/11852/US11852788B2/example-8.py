"""Wide-angle lens, 5 elements, 3.08 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2047733, -0.2116709, 0.7207254, -1.959461, 3.677182, -4.553907, 3.54676, -1.579975, 0.3029676),
    2: (0.0, 0.3238716, 0.2453314, -1.351057, 2.999893, 9.824888, -68.35992, 159.9587, -174.123, 71.89177),
    4: (0.0, 0.01805472, -0.05845174, -0.0949571, 0.2525073, 1.112987, -12.72507, 37.23863, -51.05478, 27.41126),
    5: (1.232934, 0.07222558, -0.2037745, 1.256524, -6.088693, 17.37433, -31.57774, 34.94834, -21.29842, 5.374564),
    6: (0.0, -0.1655516, 0.3568758, -1.43726, 4.696106, -10.37823, 14.291, -11.83389, 5.394578, -1.034339),
    7: (0.0, -0.2092608, 0.2083411, -0.3096317, 0.5722463, -0.9702865, 1.052234, -0.6663575, 0.222786, -0.0295424),
    8: (0.0, 0.04660361, 0.0718716, -0.3466656, 0.7165061, -0.8588086, 0.625483, -0.272517, 0.06485538, -0.006486042),
    9: (-4.157407, -0.05618232, 0.05495606, -0.1392649, 0.2122321, -0.172389, 0.07920054, -0.01945869, 0.002133437, -5.260105e-05),
    10: (0.0, 0.1328605, -0.1929751, 0.001838768, 0.1580826, -0.1945214, 0.1317885, -0.05488294, 0.01279521, -0.001246567),
    11: (0.0, 0.2389705, -0.3813978, 0.2466878, -0.08722069, 0.01643002, -0.001070797, -0.0001446807, 2.93232e-05, -1.445238e-06),
    12: (-21.36723, -0.101779, -0.1184331, 0.1565516, -0.07812172, 0.02187743, -0.00372679, 0.0003843511, -2.21318e-05, 5.474442e-07),
    13: (-4.67672, -0.143432, 0.06883802, -0.01692185, 0.001159647, 0.0004161284, -0.0001209302, 1.405625e-05, -7.963498e-07, 1.809117e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.5055, 0.3275, 1.544),  # 1
    (2.3142, 0.4175, None),
    (0.0, 0.0451, None),
    (-1625.448, 0.6417, 1.544),
    (-1.6118, 0.0471, None),  # 5
    (3.5474, 0.3, 1.671),
    (2.0059, 0.2647, None),
    (20.0378, 1.537, 1.535),
    (-1.5588, 0.2177, None),
    (0.0, 0.4104, 1.671),  # 10
    (0.0, 0.1428, None),
    (3.7875, 0.58, 1.614),
    (1.1693, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3584, None),  # 15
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
