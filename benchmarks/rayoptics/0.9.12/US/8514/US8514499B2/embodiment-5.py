"""Miniature camera lens, 6 elements, 5.44 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.164565, -0.000314167, -0.00846548, 0.0119636, -0.0164787, 0.00989954, -0.00327519),
    3: (-1.0, -0.0492715, 0.045761, -0.0128302, -0.0287535, 0.0223738, -0.00527815),
    4: (-50.0, -0.0894354, 0.136895, -0.0768917, -0.00157916, 0.0211225, -0.00582976),
    5: (-74.699, -0.0395349, 0.0845292, -0.0521843, 0.0131039, 0.00323546, -0.000706826),
    6: (-1.0, -0.0822272, -0.00743663, -0.00252959, 0.00512519, -0.00593546, 0.00202286),
    7: (-1.0, -0.0429025, -0.0117715, 0.00199724, 0.0011813, -0.00039685, -7.58004e-06),
    8: (-1.65525, 0.147088, -0.183825, 0.122958, -0.058818, 0.0167482, -0.00201003),
    9: (-0.548951, 0.0758604, -0.0571037, 0.0335444, -0.0150888, 0.00383875, -0.00034732),
    10: (-10.6498, -0.0905907, 0.0426649, -0.0142043, 0.00205352, -0.000143183, 3.68108e-06),
    11: (-7.90727, -0.0310295, 0.002084, 0.00656236, -0.00328956, 0.000596418, -3.85082e-05),
    12: (-4.78947, -0.0407921, 0.00917998, -0.000730836, 2.98991e-07, 3.0775e-06, -1.30838e-07),
    13: (-9.04532, -0.0300099, 0.00582469, -0.000885789, 7.65081e-05, -3.5919e-06, 6.62202e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.28, None),  # 1
    (2.17128, 0.854, 1.544),
    (-17.4825, 0.095, None),
    (-12.5, 0.25, 1.64),
    (7.9665, 0.636, None),  # 5
    (-10.282, 0.731, 1.544),
    (-7.7243, 0.611, None),
    (-1.25691, 0.28, 1.64),
    (-1.68581, 0.05, None),
    (6.1968, 0.75, 1.544),  # 10
    (-1.82273, 0.306, None),
    (-7.1648, 0.501, 1.544),
    (1.71743, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.571, None),  # 15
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
