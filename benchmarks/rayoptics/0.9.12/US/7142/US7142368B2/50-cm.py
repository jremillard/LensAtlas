"""Phone camera lens with a liquid lens for focusing, set to 50 cm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it
DISTANCE = 500.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.045245, 0.00774796, 0.0084495, -0.0129965, 0.00814267, -0.00142054),
    6: (0.0, -0.0182173, 0.0119808, -0.0267056, 0.0254854, -0.00582323),
    7: (-0.848127, 0.0306269, 0.0080119, 0.0648158, -0.0295118, 0.00369651),
    8: (-2.483518, -0.109113, 0.0538957, 0.0130828, -0.00680272, 0.000575392),
    9: (-4.81634, -0.0209989, 0.013653, -0.00436719, 0.000659467, -3.97278e-05),
    10: (-11.908208, -0.033809, 0.0133252, -0.00278504, 0.000279674, -1.1641e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (2.73318, 0.85, 1.53),
    (0.0, 0.357, 1.35),
    (-27.959, 0.143, 1.45),
    (0.0, 0.55, 1.53),  # 5
    (-21.51935, 0.74807, None),
    (-0.96679, 0.65, 1.608),
    (-1.04457, 0.1, None),
    (4.05002, 1.320015, 1.53),
    (2.24942, 0.82298, None),  # 10
    (0.0, 0.55, 1.517),
    (0.0, 0.677388, None),  # 12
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
