"""Eyepiece for an electronic viewfinder, 5 elements, 22.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (4.392, 5.259),
    2: (5.24, 4.411),
    3: (5.927, 3.724),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.000326544, -2.58067e-05, 0.0),
    6: (-0.504712, 0.000155251, 8.71566e-07, 0.0),
    7: (-1.24408, -0.000160114, 0.0, 0.0),
    10: (-2.37653, -0.00015624, 1.01492e-06, -2.12223e-09),
    11: (0.0, -0.000120623, 1.29036e-06, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.7, 1.5168),  # 1
        (0.0, 1.8825, None),
        (0.0, 1.5, 1.48749),
        (25.8763, d4, None),
        (-4.657, 1.4986, 1.74397),  # 5
        (-4.2025, 2.0916, None),
        (-5.5419, 2.0, 1.6819),
        (16.0227, 1.2716, None),
        (15.117, 1.5004, 1.64838),
        (-10.6245, d10, None),  # 10
        (18.6506, 1.0, 1.56069),
        (0.0, 19.0, None),
        (0.0, 0.0, None),  # 13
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
