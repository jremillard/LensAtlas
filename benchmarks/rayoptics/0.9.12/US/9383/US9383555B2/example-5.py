"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0061685644, 0.00037629714, 0.00013294315, -0.00066272661, -0.00010153078, 2.5123572e-05, 1.6046661e-06, 7.000673e-06),
    7: (-1.0, 0.001490289, 2.0516194e-05, -0.0028366138, 0.00053871721, 0.00061670732, -0.00041231674, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.0025747681, -0.0051166286, 0.00039464087, -0.00012102856, -4.4050934e-05, 7.5969523e-06, -1.1478378e-05, -1.6073373e-05),
    10: (-1.0, -4.1549964e-05, 0.0044397957, 0.00021703092, -0.00022253916, -3.0924771e-05, 0.00012146325, 0.0, 0.0),
    11: (-1.0, -0.0069812796, 0.0096093236, 0.0012503105, -0.0020045277, -0.00085740078, 0.00036539968, 0.0, 0.0),
    12: (-1.0, -0.017871411, 0.014075293, -0.0046420608, -0.0015497149, -0.00026000809, 9.5510122e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.3949, 1.00005, 1.5891),  # 1
    (3.2572, 1.68493, None),
    (8.3055, 3.00019, 1.883),
    (-5.7302, 2e-05, None),
    (0.0, 0.68002, None),  # 5
    (-4.4415, 0.7, 1.6336),
    (9.1118, 0.15, None),
    (3.9439, 2.30004, 1.5339),
    (-4.0317, 0.2, None),
    (-10000.0, 1.80007, 1.5339),  # 10
    (-12.4755, 0.50037, None),
    (-8.8343, 0.7, 1.6336),
    (0.0, 3.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.36647, None),  # 15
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
