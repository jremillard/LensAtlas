"""Camera lens, 3 elements, 5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 0.0074240079, 0.10314786, -0.28038367, -0.093836004, 0.5618976, 0.16700731, -0.90214939),
    5: (0.0, 0.048190457, -0.026627216, 0.016146376, 0.0051990544, -0.0029898661, -0.002458555, 0.0010958537),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.484628, 1.048, 1.517),  # 1
    (3.87226, 0.2052, None),
    (0.0, 0.8341, None),
    (-1.050646, 0.6998, 1.59),
    (-1.709228, 0.0808, None),  # 5
    (4.370839, 1.4786, 1.53),
    (22.94755, 1.2229, None),
    (0.0, 0.406, 1.517),
    (0.0, 0.025, None),  # 9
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
out["bf"] = focus(lens)
print(json.dumps(out))
