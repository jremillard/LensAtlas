"""Close-up lens with a prism, 4 elements, 0.633 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.031  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0351603, -0.00198452, 0.0, 0.0),
    7: (0.0, -0.195001, 0.00145796, 0.0, 0.0),
    8: (0.0, -0.0220193, 0.0072395, -0.0061838, 0.00875043),
    10: (0.0, 0.0981131, 0.00415516, -0.0151055, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.659, 1.0, 1.7859),  # 1
    (1.803, 1.92, None),
    (-4.433, 1.7, 1.52542),
    (0.0, 1.69, 1.52542),
    (-12.356, 0.2, None),  # 5
    (0.0, 0.56, None),
    (-8.014, 1.7, 1.52542),
    (-1.338, 0.2, None),
    (2.431, 1.2, 1.52542),
    (87.556, 0.67, None),  # 10
    (0.0, 0.5, 1.51633),
    (0.0, 0.47, None),  # 12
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
out["f_860nm"] = None  # this program cannot calculate it
print(json.dumps(out))
