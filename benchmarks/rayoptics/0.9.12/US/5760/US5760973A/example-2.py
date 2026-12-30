"""Camera lens, 7 elements, 28.8 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12
    1: (19.56999,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6157, -1.981e-05, -1.4141e-06, 4.4671e-08, -6.2712e-10),
    11: (0.8971, -5.8969e-05, 3.4204e-06, -1.2977e-07, 1.8051e-09),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-26.372, 0.9, 1.68682),  # 1
        (36.978, 0.1, None),
        (12.359, 3.39, 1.82907),
        (-12.344, 0.8, 1.75273),
        (-44.069, 0.8, None),  # 5
        (0.0, 2.15, None),
        (-11.067, 0.8, 1.54331),
        (30.398, 4.28, 1.834),
        (-7.748, 0.8, 1.74512),
        (-19.873, 1.89, None),  # 10
        (-9.934, 1.0, 1.62765),
        (-16.185, d12, None),  # 12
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
