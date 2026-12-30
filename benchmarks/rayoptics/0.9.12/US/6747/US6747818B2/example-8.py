"""Document scanner lens of 4 elements, 63.63 mm, f/5.01, example 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1e-06  # of the object

POSITIONS = {  # d10
    1: (4.694238,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.66708e-06, -1.16532e-08, 2.1479e-10, -1.33775e-12),
    9: (0.0, -1.46868e-05, 4.32801e-08, -5.3563e-11, 2.59883e-14),
    10: (0.0, -1.60498e-05, 3.0802e-08, -2.84394e-11, 1.00585e-14),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.2, 1.5168),  # 1
        (0.0, 455.57, None),
        (35.539, 4.88, 1.48749),
        (212.293, 9.32, None),
        (-51.136, 8.0, 1.72825),  # 5
        (516.722, 2.35, None),
        (310.769, 8.0, 1.6935),
        (-42.331, 67.1, None),
        (-51.91, 2.0, 1.53046),
        (106.745, d10, None),  # 10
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
