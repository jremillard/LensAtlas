"""Digital still camera lens, 5 elements, 0.94185 to 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d2, d12
    1: (1.0, 0.276815),
    2: (1.17, 0.2781101),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.107887, 0.0337571, -0.0837316),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (6.561, 0.14, 1.772499),  # 1
        (1.1, d2, None),
        (1.186, 0.4, 1.772499),
        (-3.441, 0.1, None),
        (0.0, 0.51, None),  # 5
        (-0.539, 0.1, 1.84666),
        (4.804, 0.5, 1.6779),
        (-0.763, 0.04, None),
        (2.452, 0.36, 1.772499),
        (-3.035, 0.4, None),  # 10
        (0.0, 0.68, 1.51633),
        (0.0, d12, None),  # 12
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
