"""Relay lens of an endoscope, 1:1, NA 0.1043, two rods and a lens between them. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 6.66  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.0013571, -1.4768e-05),
    3: (0.0, 0.0042995, -0.00018236),
    5: (0.0, -0.0039558, 0.00018236),
    6: (0.0, -0.0013571, 1.4768e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.3953, 36.67, 1.6968),  # 1
    (-6.5914, 4.17, None),
    (-6.1802, 2.5, 1.62041),
    (-3.3, 2.5, 1.6398),
    (6.3755, 4.17, None),  # 5
    (6.5914, 36.67, 1.6968),
    (-24.3953, 6.66, None),  # 7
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
