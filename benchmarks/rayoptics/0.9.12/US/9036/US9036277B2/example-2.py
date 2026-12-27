"""US9036277B2/example-2: five-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

L1 = L2 = L3 = L4 = (1.535, 56.1)
L5 = (1.634, 23.9)

ROWS = [  # radius (0 is flat), thickness, glass, then K, A4 and A6
    (84.529, 0.45, L1, 0.0, 4.189e-04, 5.72e-05),
    (2.77, 0.85, None, 0.0, 5.528e-03, 8.078e-04),
    (6.436, 0.615, L2, 0.0, -5.022e-02, 4.1e-03),
    (1.854, 1.669, None, 0.0, -7.165e-02, 8.411e-03),
    (3.532, 1.327, L3, 0.0, -1.13e-02, -1.217e-03),
    (-5.113, 0.97, None, 0.0, -2.008e-02, 1.895e-03),
    (3.758, 1.242, L4, 0.0, -2.164e-02, -1.941e-03),
    (-1.909, 0.1, None, 0.0, 2.324e-02, 4.284e-04),
    (-1.767, 0.337, L5, 0.0, 5.041e-02, -1.857e-03),
    (-11.803, 0.7, None, 0.0, 2.21e-02, -5.974e-03),
    (0.0, 0.7, (1.517, 64.1)),
    (0.0, 3.567, None),
]


def build(rows, stop, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS, 6, 3.02 / 3.1))}
for number, first in enumerate((0, 2, 4, 6, 8), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 1, 0.1))
print(json.dumps(out))
