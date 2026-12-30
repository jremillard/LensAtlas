"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0644, -0.0092342, 0.0050324, -0.026653, 0.02644, -0.017482, 0.0061915, -0.0020927, 0.00079066, -0.00013356),
    2: (4.9317, 0.0097209, -0.083183, 0.090233, -0.16876, 0.21916, -0.14943, 0.053182, -0.0088923, 0.00045914),
    3: (-86.0357, -0.014075, -0.04714, 0.068242, -0.12815, 0.21176, -0.18624, 0.086419, -0.020106, 0.0018485),
    4: (-24.3242, -0.031477, -0.028394, 0.12564, -0.33625, 0.63924, -0.7262, 0.4712, -0.16304, 0.023708),
    5: (-1.3248, -0.072812, 0.013616, -0.04677, -0.0034866, 0.13808, -0.23066, 0.19193, -0.079943, 0.013546),
    6: (7.7166, -0.03767, -0.065114, 0.17541, -0.69797, 1.5051, -1.8262, 1.2922, -0.49878, 0.081367),
    7: (10.5221, 0.013838, -0.44358, 0.72244, 0.48131, -3.6762, 6.4611, -5.7095, 2.5787, -0.47513),
    8: (38.3944, 0.1425, -0.92195, 2.2644, -3.416, 3.4909, -2.2888, 0.887, -0.17902, 0.01368),
    9: (12.8192, 0.14809, -0.5284, 0.83337, -0.82581, 0.45574, -0.066094, -0.071779, 0.04188, -0.0071393),
    10: (-52.4245, 0.050964, -0.082154, 0.04628, -0.016705, 0.0035353, -0.00047943, 0.00014868, -5.3387e-05, 6.6032e-06),
    11: (-45.304, -0.053694, 0.054573, -0.13589, 0.1426, -0.081957, 0.027941, -0.0055744, 0.00059588, -2.6097e-05),
    12: (-7.064, 0.0076327, 0.1465, -0.33971, 0.29058, -0.12899, 0.032013, -0.0043261, 0.00027508, -4.8633e-06),
    13: (-0.0452, 0.087676, 0.027705, -0.27694, 0.30577, -0.1607, 0.047605, -0.0081345, 0.00074911, -2.8817e-05),
    14: (-15.7887, 0.041941, -0.12397, 0.096381, -0.041217, 0.01057, -0.001658, 0.00015525, -7.912e-06, 1.6653e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.846, 0.6747, 1.55),  # 1
    (5.2455, 0.1, None),
    (10.6222, 0.2, 1.67),
    (3.632, 0.2, None),
    (2.1915, 0.4367, 1.55),  # 5
    (8.5384, 0.4486, None),
    (-4.9798, 0.2, 1.65),
    (-8.6768, 0.1668, None),
    (8.0741, 0.6323, 1.55),
    (7.908, 0.1741, None),  # 10
    (5.7297, 0.6412, 1.65),
    (-3.8977, 0.1825, None),
    (-2.6256, 0.2115, 1.54),
    (3.0993, 0.73, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
