"""Symmetric wide-angle copying lens, 140 mm F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.1552e-08, -7.3194e-12, -7.4588e-15, 9.3016e-17, 0.0),
    2: (0.0, 6.1558e-19, 3.2911e-19, 4.6912e-20, 4.2997e-17, 1.6241e-19),
    16: (0.0, -6.1558e-19, -3.2911e-19, -4.6912e-20, -4.2997e-17, -1.6241e-19),
    17: (0.0, 3.1552e-08, 7.3194e-12, 7.4588e-15, -9.3016e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-353.627, 2.26, 1.59551),  # 1
    (267.305, 1.307, None),
    (30.696, 7.3, 1.765),
    (57.411, 1.963, None),
    (39.567, 2.404, 1.683),  # 5
    (23.036, 2.767, None),
    (60.748, 3.426, 1.717),
    (128.142, 5.241, None),
    (0.0, 5.241, None),
    (-128.142, 3.426, 1.717),  # 10
    (-60.748, 2.767, None),
    (-23.036, 2.404, 1.683),
    (-39.567, 1.963, None),
    (-57.411, 7.3, 1.765),
    (-30.696, 1.307, None),  # 15
    (-267.305, 2.26, 1.59551),
    (353.627, 255.0, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
