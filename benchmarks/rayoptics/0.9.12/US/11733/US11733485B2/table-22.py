"""Miniature camera lens, 6 elements, 1.5 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.3544, -0.30616, -0.71679, -47.569, 773.93, -10050.0, 79058.0, -360310.0, 859440.0, -800360.0),
    2: (1.927, -8.7266, 9.7672, 296.45, 181.72, -54595.0, 619770.0, -3336700.0, 9208900.0, -10509000.0),
    3: (-10.8922, -3.8149, -31.509, 435.22, 7698.9, -207490.0, 2062500.0, -10956000.0, 30962000.0, -36736000.0),
    4: (-2.3666, -1.7264, 24.595, -860.33, 31045.0, -578250.0, 6029300.0, -36280000.0, 118190000.0, -161860000.0),
    5: (-1.2323, -2.6235, 47.573, -1333.4, 35374.0, -587410.0, 5915400.0, -35604000.0, 118560000.0, -169250000.0),
    6: (9.5834, -0.10282, -4.0256, 223.53, -5529.3, 92194.0, -953080.0, 5926500.0, -20069000.0, 27669000.0),
    8: (-0.1793, 5.9983, 84.255, -6339.5, 299410.0, -8535300.0, 152930000.0, -1678100000.0, 10315000000.0, -27179000000.0),
    9: (-23.6413, -16.681, 415.5, -9417.9, 174980.0, -2342900.0, 21126000.0, -120500000.0, 391350000.0, -549860000.0),
    10: (-29.5381, -13.861, 245.55, -5915.0, 111490.0, -1445000.0, 12040000.0, -61143000.0, 171040000.0, -199170000.0),
    11: (-10.5193, -0.4237, -99.529, 1811.6, -17264.0, 99567.0, -359830.0, 802600.0, -1019800.0, 570810.0),
    12: (-43.6792, 1.8655, -98.874, 1497.0, -12692.0, 66731.0, -223110.0, 463920.0, -549820.0, 284840.0),
    13: (23.0099, -2.1731, 4.6685, 21.227, -238.51, 973.4, -2230.4, 2978.9, -2173.3, 649.56),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9195, 0.2, 1.58),  # 1
    (0.8788, 0.025, None),
    (0.6954, 0.15, 1.63),
    (0.4427, 0.025, None),
    (0.4275, 0.2865, 1.54),  # 5
    (-1.4413, 0.025, None),
    (0.0, 0.3476, None),
    (-0.321, 0.2, 1.65),
    (-0.7549, 0.025, None),
    (1.0717, 0.2, 1.54),  # 10
    (0.7414, 0.041, None),
    (1.0048, 0.2206, 1.67),
    (3.5183, 2.071, None),  # 13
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
