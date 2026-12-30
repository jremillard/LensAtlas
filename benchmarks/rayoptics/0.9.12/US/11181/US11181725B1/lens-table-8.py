"""Camera lens, 7 elements, 2.488 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.004176196, 0.0002551296, 0.0),
    14: (0.0, 0.0005408879, -0.0001377101, 4.3509e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (48.51387, 0.75, 1.805189),  # 1
    (2.913425, 2.542139, None),
    (-3.56499, 0.41003, 1.592824),
    (23.21659, 0.285732, None),
    (-106.072, 1.990305, 1.774002),  # 5
    (-5.01782, 0.08525, None),
    (3.699987, 1.709776, 1.910826),
    (7.249787, 1.680685, None),
    (0.0, 0.067821, None),
    (3.705912, 1.293843, 1.592824),  # 10
    (-1.97141, 0.447431, 1.846666),
    (9.032643, 1.062894, None),
    (4.139499, 1.770446, 1.608858),
    (-9.27378, 0.5, None),
    (0.0, 0.5, 1.516797),  # 15
    (0.0, 0.724835, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.4, None),  # 18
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
