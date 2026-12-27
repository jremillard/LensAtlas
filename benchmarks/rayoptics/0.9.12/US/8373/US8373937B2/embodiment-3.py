"""US8373937B2/embodiment-3: two-element lens, f/3. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, -0.104, None),
    (0.497, 0.335, (1.53, 55.8), 0.0213205, -1.35579e-01, 5.83765, -1.2161e+01, -2.46772e+02, 2.68401e+03, -5.72799e+03, 4.52619e+03),
    (1.04105, 0.292, None, 9.01904, 6.43032e-01, -1.93627e+01, 2.4455e+02, -6.44429e+02, -9.37903e+03, 4.97092e+04, -4.01151e+03),
    (-1.14293, 0.717, (1.583, 30.2), 9.55693, 2.57182e-01, -3.5789e+01, 4.0037e+02, -1.37003e+03, -1.00493e+04, 5.16904e+04, -4.69971e+04),
    (-1.58826, 0.3, None, 0.868756, -3.80804e-01, 4.57065, -4.39616e+01, 1.94162e+02, -4.52091e+02, 5.3268e+02, -2.53281e+02),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.255, None),
]  # fmt: skip


def focal_length(rows, epd):
    """The stop is the first surface of rows."""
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
        if i == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(ROWS, 1.89 / 3)}
for number in range(1, 3):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(ROWS[first : first + 2], 0.05)
print(json.dumps(out))
