"""Wide-angle lens, 4 elements, 0.81 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.350294, -0.0972821, 0.00865927, -0.000610211, -0.00299113, 0.00140933, 0.000113704, -4.52505e-05, -1.1785e-05, -2.93356e-06, -1.40471e-06, 8.96169e-07, -4.38178e-08, 3.30664e-08, 2.91481e-09, -4.34611e-09, -6.61438e-10, 2.44821e-10),
    4: (-1.0, 0.643251, -0.650208, 0.462908, 0.317922, -0.152932, -0.242588, -0.070101, 0.0833222, 0.0558613, -0.0111152, 0.0166304, -0.0087774, -0.00587103, -0.00319375, 0.00099907, 0.000832079, 0.000692359, -0.000347564),
    5: (-1.0, 0.17768, -0.214842, 0.292142, 0.0349672, -0.355096, 0.293952, -0.0886525, 0.0294171, -0.0322622, 0.00775186, -0.00599625, 0.00552209, 0.00352065, 0.00150442, -0.00206784, -0.000362531, -0.00051334, 0.00038394),
    6: (-1.0, -0.0505897, 0.336147, -0.290104, -0.210587, 0.549449, -0.267797, 0.251945, -0.105868, 0.0772248, 0.0623248, -0.512694, -0.422142, -0.012177, 0.132531, -0.193314, 1.76351, -0.331548, -0.625614),
    8: (-1.0, -0.141831, 1.44314, -9.40466, 32.4715, -70.1874, 118.628, -249.235, 518.242, 430.297, -5908.09, 11817.7, -4931.07, 873.618, -27974.6, 27141.9, 50387.6, -90354.8, 38400.1),
    9: (-1.0, 0.0870918, -0.837384, 2.79326, -4.09048, 1.63382, 1.07367, 1.10332, -1.31329, -4.73879, 6.12416, -1.36709, -0.0715764, -0.627533, 0.088629, -0.156858, 0.462596, -0.182878, -3.00311e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.3342, 1.2, 1.7762),  # 1
    (4.3591, 2.7547, None),
    (-1.1555, 1.1, 1.53341),
    (19.4375, 0.4439, None),
    (2.2213, 2.018, 1.61965),  # 5
    (-104.0112, 0.5133, None),
    (0.0, 0.05, None),
    (22.3839, 1.4881, 1.53341),
    (-1.0113, 2.039509, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
