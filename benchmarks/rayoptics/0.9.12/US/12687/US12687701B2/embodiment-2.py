"""Camera lens, 7 elements, 6.234 mm, f/1.646. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 555.0  # nm
STOP = 4
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (57.849, 0.0071023, -0.00097598, 9.1746e-05, -5.6632e-06, 2.1377e-07, -4.3503e-09, 3.8291e-11),
    2: (-4.9607, 0.0084447, -0.00064118, -3.759e-05, 2.2297e-05, -3.1361e-06, 2.0664e-07, -5.4356e-09),
    11: (0.0, 0.0019131, -4.9596e-05, 3.359e-06, -1.3566e-07, -4.6087e-09, 5.559e-10, -1.3471e-11),
    12: (-17.843, 0.0024693, 9.4129e-05, -3.1533e-06, 5.8728e-08, 2.9276e-09, -4.7868e-11, -6.7426e-12),
    13: (-3.7805, -0.0067012, 0.00069499, -4.3513e-05, 1.7468e-06, -4.1743e-08, 5.6335e-10, -4.0771e-12),
    14: (-4.2436, -0.0055354, 0.00052869, -3.3164e-05, 1.3355e-06, -3.2906e-08, 4.8261e-10, -4.1899e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-32.892, 0.416, 1.7738),  # 1
    (10.971, 1.972, None),
    (-6.886, 4.566, 1.497),
    (-7.447, 0.05, None),
    (9.717, 4.5, 1.6131),  # 5
    (-15.693, 1.463, None),
    (7.524, 2.72, 1.497),
    (-7.0, 0.0, None),
    (-7.0, 0.939, 1.7283),
    (19.0, 0.381, None),  # 10
    (5187.223, 2.951, 1.5831),
    (-6.196, 0.8, None),
    (4.801, 0.494, 1.8514),
    (2.964, 1.99, None),
    (0.0, 0.9, 1.5168),  # 15
    (0.0, 0.288, None),  # 16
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
