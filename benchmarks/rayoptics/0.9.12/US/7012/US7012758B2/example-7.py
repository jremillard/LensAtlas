"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.56092e-06, -1.07252e-09, -5.3066e-12, 7.06521e-15),
    6: (-0.88586, -5.72028e-06, -9.47631e-09, -1.03887e-11, 1.03152e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (69.5246, 3.2, 1.6031),  # 1
    (35.86, 11.8319, None),
    (62.9462, 2.5, 1.713),
    (28.5592, 7.7743, None),
    (36.5579, 3.0, 1.5305),  # 5
    (16.26, 20.0, None),
    (0.0, 57.0, 1.5168),
    (0.0, 5.0, None),
    (147.4, 4.1188, 1.7859),
    (-141.423, 9.1913, None),  # 10
    (43.547, 2.8061, 1.834),
    (89.1265, 24.2016, None),
    (0.0, 5.1237, None),
    (-50.4055, 1.0, 1.8061),
    (22.3286, 3.5343, 1.4875),  # 15
    (-34.0753, 14.1839, None),
    (111.468, 1.2, 1.8061),
    (44.3428, 7.3986, 1.4875),
    (-34.4194, 0.2, None),
    (32.8943, 6.704, 1.497),  # 20
    (-104.929, 4.8367, None),
    (0.0, 24.0, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 25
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
