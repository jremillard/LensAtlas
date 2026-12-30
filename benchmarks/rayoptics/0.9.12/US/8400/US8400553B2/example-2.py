"""Miniature camera lens, 4 elements, 3.73 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.341349, -0.02007021, -0.01106055, -0.01689879, -0.00650242, 0.02140298),
    2: (-1.16049, 0.01682378, -0.04383945, 0.03964886, -0.01395177, -0.01142177),
    3: (0.0, -0.04114429, 0.01786467, 0.02697927, -0.01414375, -0.003818521),
    4: (-4.744118, 0.004082183, 0.003758854, 0.005057272, 0.0001194627, -0.001128436),
    5: (-79.06663, 0.04251624, -0.01457058, 0.003185188, -0.0002189525, 5.645028e-06),
    6: (-4.018732, -0.02968394, 0.01986753, -0.005355328, 0.002209976, -0.000355511),
    7: (-3.511554, -0.0774555, 0.01323251, -5.785716e-05, -0.0001231717, 5.863425e-06),
    8: (-4.292538, -0.04398945, 0.009289002, -0.001866142, 0.0002012559, -8.588492e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5261, 1.067, 1.5311),  # 1
    (-2.0367, 0.098, None),
    (170.3, 0.566, 1.607),
    (1.8725, 0.572, None),
    (-6.9959, 0.928, 1.5311),  # 5
    (-1.2773, 0.098, None),
    (3.0277, 0.718, 1.5311),
    (1.0489, 0.873, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.033454, None),  # 10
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
