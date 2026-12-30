"""Viewfinder of the reversed Galilean type, angular magnification 0.508. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11
    1: (2.4685, 0.4089),
    2: (1.4061, 1.4713),
    3: (0.3438, 2.5336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.00045639921, -6.9757365e-06, 4.7475882e-08, -1.1088672e-10),
    13: (0.0, 0.00048784631, -6.3970454e-06, 3.193077e-08, 5.52303e-11),
}  # fmt: skip


def rows(d9, d11):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-91.4527, 1.0, 1.5168),  # 1
        (16.2415, 2.1653, None),
        (-9394.8803, 0.7, 1.741),
        (36.0206, 0.9365, None),
        (0.0, 7.6344, 1.70155),  # 5
        (0.0, 7.6344, 1.70155),
        (0.0, 0.0187, None),
        (-228581.908, 0.5989, 1.89286),
        (29.7673, d9, None),
        (22.724, 3.8345, 1.95375),  # 10
        (-34.4243, d11, None),
        (-29.4205, 0.6153, 1.63351),
        (-64.505, 0.3048, None),
        (0.0, 1.0, 1.5168),
        (0.0, 17.5, None),  # 15
        (0.0, 0.0, None),  # 16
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre_1"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["dioptre_2"] = 1000 / focus(lens)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["dioptre_3"] = 1000 / focus(lens)
print(json.dumps(out))
