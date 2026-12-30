"""Folded mirror tele lens for a phone camera, 15.728 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0017768, 0.00036557, -0.00012275, 2.6541e-05, -3.6284e-06, 3.1446e-07, -1.6195e-08, 4.4886e-10, -5.1551e-12),
    2: (0.0, -0.003694, 0.0015052, -0.00038254, 6.2797e-05, -6.4839e-06, 4.165e-07, -1.5174e-08, 2.6307e-10, -1.2449e-12),
    4: (0.0, -0.0028466, 0.0025549, -0.00070037, 0.00011943, -1.3521e-05, 1.0199e-06, -4.9337e-08, 1.3856e-09, -1.7242e-11),
    5: (0.0, -0.00039918, 0.00024547, -5.3237e-05, 6.7331e-06, -5.7194e-07, 3.2624e-08, -1.1974e-09, 2.5378e-11, -2.3548e-13),
    6: (0.0, -0.0028466, 0.0025549, -0.00070037, 0.00011943, -1.3521e-05, 1.0199e-06, -4.9337e-08, 1.3856e-09, -1.7242e-11),
    7: (0.0, -0.003694, 0.0015052, -0.00038254, 6.2797e-05, -6.4839e-06, 4.165e-07, -1.5174e-08, 2.6307e-10, -1.2449e-12),
    8: (0.0, -0.0040883, 0.00083523, -0.0022023, 0.0030374, -0.0023808, 0.0011032, -0.0003036, 4.6046e-05, -2.9773e-06),
    9: (0.0, -0.003694, 0.0015052, -0.00038254, 6.2797e-05, -6.4839e-06, 4.165e-07, -1.5174e-08, 2.6307e-10, -1.2449e-12),
    10: (0.0, 0.012449, -0.013765, 0.015168, -0.013212, 0.0077252, -0.0028756, 0.00065513, -8.3411e-05, 4.5547e-06),
    11: (0.0, 0.014513, -0.014654, 0.010589, -0.0056628, 0.002007, -0.00045233, 6.2227e-05, -4.7643e-06, 1.556e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.03529, 1.499, 1.5831),  # 1
    (-16.34165, 0.076, None),
    (0.0, 1.155, None),
    (-6.88423, 1.167, 1.5831),
    (-11.28599, -1.167, "mirror"),  # 5
    (-6.88423, -1.231, None),
    (-16.34165, -1.108, 1.5831),
    (-8.1711, 1.108, "mirror"),
    (-16.34165, 2.719, None),
    (-2.34702, 1.152, 1.6889),  # 10
    (-3.14398, 0.382, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.235, None),  # 13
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
