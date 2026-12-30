"""Miniature camera lens, 6 elements, 5.175 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.4367, 0.0, -0.00831218, 0.0, 0.00425279, 0.0, -0.00476301, 0.0, -0.00113076, 0.0, 0.000315131, 0.0, 0.00149756, 0.0, -0.000861222),
    4: (10.0, 0.0, -0.0339478, 0.0, 0.0674114, 0.0, -0.0584572, 0.0, 0.0115331, 0.0, 0.00896741, 0.0, -0.00671059, 0.0, 0.00143163),
    5: (10.0, -0.0108927, -0.0105663, -0.119168, 0.426016, -0.472921, 0.2785, -0.134109, 0.0410709, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.1351, 0.00943473, -0.0632732, 0.0932421, 0.0173826, -0.0230533, -0.0114047, -0.0199841, 0.0222481, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0028257, -0.0457685, -0.0206937, 0.0234206, 0.00752085, -0.00766681, -0.00420704, 2.22569e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-12.9731, -0.0317101, -0.0359803, 0.00473245, -0.00824162, -0.012325, 0.0105482, 0.00795228, -0.00575629, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.00767593, -0.0658527, -0.0552321, 0.116295, 0.0163364, -0.142187, 0.111034, -0.0278507, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (10.0, 0.0913419, -0.207093, 0.135584, -0.0188624, -0.00258317, 0.0014339, -0.00126162, 9.79663e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.2461, 0.0200349, -0.0347403, -0.00951093, -0.000180772, 0.00105088, 0.000460889, -8.03238e-05, -0.000311872, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.0277716, 1.67979e-05, -0.00620993, -0.00254983, -0.000629161, 1.16366e-06, 0.000149694, 0.000151793, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-12.0, 0.0, -0.132191, 0.0, 0.0292668, 0.0, -0.00298105, 0.0, -0.000175756, 0.0, 4.87059e-05, 0.0, 3.79474e-07, 0.0, 0.0),
    14: (-3.5343, -0.11399, 0.0299548, -0.0079932, 0.00022916, 0.00304995, -0.000937427, 5.485e-05, -4.66081e-05, -5.45639e-06, 5.91255e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.33, None),  # 1
    (0.0, -0.33, None),
    (2.0166, 0.856, 1.534),
    (122.6989, 0.07, None),
    (191.0352, 0.297, 1.635),  # 5
    (4.173, 0.527, None),
    (5.0012, 0.753, 1.534),
    (6.8549, 0.365, None),
    (-7.6274, 0.535, 1.534),
    (-6.4979, 0.063, None),  # 10
    (11.0, 0.816, 1.534),
    (-100.0, 0.524, None),
    (1.928, 0.596, 1.534),
    (1.046, 0.561, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.21, None),  # 16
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
