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
    2: (-0.1173, -8.62873e-06, 3.19882e-08, -1.67085e-10, 2.48803e-13, -6.12963e-18, -4.44236e-19),
    14: (0.0, -4.38734e-06, 1.05685e-09, -8.03644e-13, -7.75876e-16, 7.21641e-20, 1.05743e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (28.531, 5.0, 1.493),  # 1
    (22.3378, 18.65, None),
    (-92.2092, 2.0, 1.85),
    (28.2673, 32.25, None),
    (0.0, 4.0, None),  # 5
    (101.4209, 7.42, 1.78413),
    (-78.8575, 33.19, None),
    (58.2656, 17.79, 1.4875),
    (-46.7277, 1.41, None),
    (-42.3044, 2.0, 1.84699),  # 10
    (139.4807, 0.01, None),
    (86.9467, 8.31, 1.4875),
    (-88.0848, 25.85, None),
    (75.8363, 14.56, 1.493),
    (-88.1819, 10.35, None),  # 15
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
