"""Miniature camera lens, 6 elements, 4.21 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.10615, 0.00041308, 0.021693, -0.048647, -0.01303, 0.098487, -0.077512, 0.0),
    3: (-66.567, -0.064069, 0.15537, -0.16144, 0.011494, 0.045857, -0.036527, 0.0),
    4: (-34.059, -0.080013, 0.089032, 0.054498, -0.17154, 0.048755, 0.015158, 0.0),
    5: (-5.3817, -0.022565, 0.0057639, 0.1795, -0.27242, 0.15378, -0.024257, 0.0),
    6: (-72.774, -0.030566, -0.031641, -0.0059873, 0.053973, -0.0016291, -1.8704e-08, 0.0),
    7: (-90.0, -0.078672, -0.048579, 0.027254, -0.025481, -0.0018195, -1.8717e-08, 0.0),
    8: (-88.698, -0.13676, -0.079805, 0.047886, -0.065377, 0.021077, 0.061853, -0.04847),
    9: (-1.4431, -0.062851, -0.045333, 0.025667, 0.039365, -0.0065484, 0.00089017, -6.8644e-09),
    10: (-3.9422, -0.063911, 0.011734, 0.10096, -0.054821, -0.0036585, 0.0049331, -0.00052009),
    11: (-0.80203, 0.13759, -0.046276, 0.029419, 0.0099451, -0.0045324, -0.003758, 0.0012345),
    12: (-23.892, -0.15806, 0.093113, -0.065765, 0.038522, -0.012227, 0.0019054, -0.00011616),
    13: (-8.5625, -0.071602, 0.030643, -0.01383, 0.0044535, -0.0009056, 0.00010206, -4.7674e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.272, None),  # 1
    (1.682, 0.573, 1.535),
    (-35.92, 0.03, None),
    (3.131, 0.221, 1.634),
    (1.627, 0.332, None),  # 5
    (-12.178, 0.3, 1.544),
    (-66.667, 0.125, None),
    (14.245, 0.245, 1.544),
    (-4.027, 0.487, None),
    (-0.793, 0.3, 1.632),  # 10
    (-1.089, 0.024, None),
    (1.979, 0.994, 1.53),
    (1.908, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.561, None),  # 15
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
