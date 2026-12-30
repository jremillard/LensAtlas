"""Miniature camera lens, 5 elements, 4.178 mm, f/1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.000119, 0.0, 0.003349588, 0.0, -0.0009016069, 0.0, 0.0001115847, 0.0, -3.611838e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.0275008, 0.0, 0.002985867, 0.0, -0.0005583539, 0.0, 6.971573e-05, 0.0, -4.500446e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.1949546, -0.009245654, 0.01180609, -0.0122677, 0.000285153, 0.00280411, -0.01168005, 0.0006517308, 0.01567788, -0.0008300735, -0.0109931, -6.611211e-05, 0.003664273, 0.0001978951, -0.0007230438),
    4: (-23.4722, -0.01368469, 0.006279852, -0.01940008, -0.006420045, 0.001023626, 0.001993796, 0.0004511899, -0.001201437, 0.00086386, -0.000128755, -0.001312558, -0.001275343, 0.001368547, 0.0),
    6: (-0.92390476, 0.0, -0.05062274, 0.0, 0.04290068, 0.0, -0.01500587, 0.0, 0.01195254, 0.0, 0.003328796, 0.0, 0.002711207, 0.0, -0.006854147),
    7: (-1.05727654, 0.0, -0.1101066, 0.0, 0.1501998, 0.0, -0.1091395, 0.0, 0.07010048, 0.0, -0.02471107, 0.0, 0.007055736, 0.0, -0.001622285),
    8: (-0.6895159, 0.0, -0.156556, 0.0, 0.05215841, 0.0, -0.01726363, 0.0, 0.003002528, 0.0, -8.845754e-06, 0.0, -9.223378e-05, 0.0, 8.80932e-06),
    9: (-0.98217139, 0.0, -0.08825229, 0.0, 0.01038832, 0.0, 0.0009994994, 0.0, -0.0003904618, 0.0, -0.0004425986, 0.0, 0.0001715282, 0.0, -2.032296e-05),
    10: (-13.62051, 0.0, -0.03540275, 0.0, 0.008579314, 0.0, 0.0006100984, 0.0, -0.0003463127, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-9.142626, 0.0, -0.02405794, 0.0, -0.001449985, 0.0, 0.00192386, 0.0, -0.0002248906, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.3993, 0.5, 1.9),  # 1
    (-25.6679, 0.2, None),
    (1.7662, 1.119, 1.4714),
    (207.9396, 0.207, None),
    (0.0, 0.485, None),  # 5
    (-1.9685, 0.656, 1.6318),
    (-3.2046, 0.406, None),
    (1.4978, 0.487, 1.5311),
    (1.603, 0.55, None),
    (2.2477, 0.495, 1.5311),  # 10
    (1.7991, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.24, None),  # 13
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
print(json.dumps(out))
