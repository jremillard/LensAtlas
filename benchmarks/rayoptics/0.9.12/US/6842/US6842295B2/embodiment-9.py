"""Miniature camera lens, 2 elements, 4.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.06047, 0.0, 0.0715253, 0.0, -0.00928424, 0.0, 0.00373723, 0.0, -0.000222709),
    2: (-1.267306, 0.0, -0.0956477, 0.0, 0.0780424, 0.0, 0.0145746, 0.0, -0.00555543),
    3: (-0.9248751, -0.119134, -0.06461, -0.009537, -0.00858963, -0.000154465, 0.00339927, -2.62721e-06, -0.000421151),
    4: (-0.086026, -0.176537, 0.0421846, -0.00047473, -0.021658, 1.25086e-05, 0.00444663, 4.24984e-06, -0.000337243),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8735, 1.2083, 1.51081),  # 1
    (3.6085, 0.4602, None),
    (1.7947, 1.0, 1.51081),
    (1.905, 1.96112, None),  # 4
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
