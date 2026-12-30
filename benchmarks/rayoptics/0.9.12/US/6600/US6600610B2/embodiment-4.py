"""Camera lens, 5 elements, 100 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.218177, 5.278e-08, -6.4942e-11, 1.1524e-14, 3.1907e-19),
    4: (-0.037907, -4.8155e-07, -1.8429e-10, -4.6357e-15, 2.3947e-20),
    6: (0.427746, 4.1511e-07, -4.2052e-10, 4.9474e-15, 1.1689e-19),
    7: (0.079983, 3.1771e-06, -3.6556e-10, -2.1068e-15, 9.2389e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (178.2976, 2.573, 1.51823),  # 1
    (33.1904, 4.6789, None),
    (29.5255, 10.0729, 1.49023),
    (239.8455, 24.5198, None),
    (0.0, 12.8646, None),  # 5
    (-24.3565, 2.7793, 1.58364),
    (-214.4481, 0.0417, None),
    (380.3019, 10.2916, 1.713),
    (-30.779, 0.4528, None),
    (39.2748, 9.7256, 1.834),  # 10
    (34.0952, 87.036692, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
