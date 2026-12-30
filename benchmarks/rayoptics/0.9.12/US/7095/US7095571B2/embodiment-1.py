"""Small camera lens, 3 elements, with the infrared filter between lens 2 and lens 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (9.289409, -0.0929926, -0.0213666, 0.00576697, -0.0951434),
    5: (0.220806, -0.00267368, -0.0283598, 0.0312522, -0.0160052),
    8: (10.0, -0.108744, 0.00388674, 0.0124078, -0.0032684),
    9: (-5.124037, -0.0605616, 0.0102495, 6.97619e-05, -0.000243352),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.11, None),  # 1
    (1.88799, 0.8, 1.4874),
    (7.41497, 0.54, None),
    (-5.73095, 1.1, 1.5247),
    (-1.62199, 0.1, None),  # 5
    (0.0, 0.3, 1.5168),
    (0.0, 0.69, None),
    (-4.56488, 0.76, 1.607),
    (2.38436, 0.66, None),  # 9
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
lens = build(ROWS)
out["image_distance"] = focus(lens)
print(json.dumps(out))
