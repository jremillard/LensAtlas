"""Single plastic lens with parallel light inside, NA 0.47, terms up to the 40th power. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1
EPD = 0.14  # no value depends on it
DISTANCE = 13.447  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30, A32, A34, A36, A38, A40
    1: (-1.0, -0.0005363691345, 7.449719096e-06, -1.016339018e-07, -1.966773871e-07, 9.415059739e-07, -3.062418961e-06, 7.117879934e-06, -1.21417399e-05, 1.548568761e-05, -1.494984713e-05, 1.0999672e-05, -6.179572934e-06, 2.640773469e-06, -8.496807584e-07, 2.019350121e-07, -3.430083471e-08, 3.931383922e-09, -2.719506445e-10, 8.563070683e-12),
    2: (-1.0, 0.05125784921, -0.01466651437, 0.005212967886, -0.00206884828, 0.0008779736656, -0.0003892564622, 0.0001770693412, -8.084716897e-05, 3.591683212e-05, -1.493001801e-05, 5.571960943e-06, -1.796544263e-06, 4.835163117e-07, -1.051493589e-07, 1.784146723e-08, -2.259924123e-09, 2.001102091e-10, -1.101287862e-11, 2.828159074e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.519161, 3.0, 1.4848),  # 1
    (-1.417649, 2.924, None),  # 2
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
