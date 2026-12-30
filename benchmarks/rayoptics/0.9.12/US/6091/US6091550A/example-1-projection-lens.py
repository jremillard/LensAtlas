"""Wide-angle projection lens for reflective liquid crystal panels, F/2.7, screen at 845 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.0812, -5.62196e-06, 1.09438e-08, -1.32364e-10, 2.89984e-13, -6.73542e-17, -8.2521e-19),
    14: (0.0, -5.43102e-06, 2.217e-10, -5.54474e-13, -1.24165e-16, 2.82502e-19, 7.35801e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.0087, 3.32, 1.493),  # 1
    (21.0644, 13.69, None),
    (-161.7495, 2.0, 1.83408),
    (34.7412, 32.3, None),
    (0.0, 4.0, None),  # 5
    (99.8363, 7.42, 1.75275),
    (-98.174, 34.82, None),
    (60.073, 20.0, 1.51996),
    (-46.7347, 1.47, None),
    (-44.14, 8.0, 1.84349),  # 10
    (169.1924, 1.03, None),
    (79.6914, 10.0, 1.52661),
    (-104.8306, 14.34, None),
    (214.0223, 13.1, 1.493),
    (-60.5367, 11.3, None),  # 15
    (0.0, 41.23, 1.5168),
    (0.0, 6.0, None),  # 17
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
out["bf"] = focus(lens)
print(json.dumps(out))
