"""Document scanner lens of 4 elements, 41.00 mm, f/4.40, example 3. RayOptics 0.9.12.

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
    1: (3.710142,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 5.33596e-05, -4.97559e-09, -3.08944e-10, 2.95608e-12),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.2, 1.5168),  # 1
        (0.0, 431.85, None),
        (19.958, 2.24, 1.7433),
        (75.7, 2.09, None),
        (-32.834, 4.95, 1.68893),  # 5
        (22.884, 1.52, None),
        (49.445, 3.19, 1.8042),
        (-26.788, 36.82, None),
        (-16.135, 1.0, 1.53046),
        (-36.377, d10, None),  # 10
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
