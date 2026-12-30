"""Close-up lens with a prism, 5 elements, 0.719 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.035  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -0.00762116, -0.000223578, 0.000868256, -0.000198761),
    12: (0.0, 0.016986, -0.00151621, 0.00192114, -0.00037334),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.144, 1.0, 1.7859),  # 1
    (1.728, 1.5, None),
    (12.292, 1.0, 1.60311),
    (1.908, 0.9, None),
    (-8.165, 1.3, 1.60311),  # 5
    (0.0, 1.3, 1.60311),
    (-7.453, 0.2, None),
    (0.0, 0.68, None),
    (5.599, 1.87, 1.60311),
    (-9.083, 0.81, None),  # 10
    (2.47, 1.5, 1.52542),
    (-4.657, 1.57, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.45, None),  # 14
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
