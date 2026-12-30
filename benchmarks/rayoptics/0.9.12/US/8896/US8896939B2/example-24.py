"""Miniature camera lens, 4 elements, 1.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.010840884, -0.0078635056, -0.00032665411, 8.430477e-05, 3.261377e-05, 6.8435065e-06, 5.7179258e-07, -1.5398482e-07, -9.2340568e-08, -3.1584617e-08, -6.7892996e-09, -7.16837e-10, 3.3352823e-10, 2.8039043e-10, 1.3661845e-10, 4.2632244e-11, 2.4953488e-12, -7.5365998e-12),
    4: (-1.0, 0.07386387, -0.033570477, 0.012203732, 0.009682517, 0.00087431999, -0.0012179439, -0.00092445163, -0.00048554779, -0.00018757544, -2.3986395e-05, 5.54115e-05, -6.135039e-06, -2.6281426e-06, -6.7187873e-07, 5.9129031e-08, 2.6842531e-07, 2.6392422e-07, 2.1576211e-07),
    5: (-1.0, -0.027520575, 0.067983374, -0.015152928, 2.9729475e-05, 0.0037916471, 0.0015521621, -4.5484525e-06, -0.00029836287, -0.00017288676, -4.3152153e-05, 5.0316772e-05, 9.5788285e-07, -1.642981e-06, -2.4802545e-06, -1.9447676e-06, -1.2247259e-06, -2.715463e-07, 4.2258858e-07),
    6: (-1.0, 0.039132795, -0.056650187, 0.057078949, 0.10670505, 1.4658184e-05, -0.095855639, -0.056986103, -0.058655217, -0.020917184, 0.016062322, 0.13200323, 0.14549135, 0.031627017, -0.069400047, 0.16921584, -0.21987059, -0.96024239, 0.88070586),
    8: (-1.00000031, -0.039878167, -0.067597802, -0.26749893, 1.1794565, -0.93739945, -1.1779172, -0.14043204, 2.7508992, 2.657486, -2.418703, -4.4845308, -2.1773579, 1.4877129, 3.7827381, 8.2390345, 0.24455762, -19.020265, 10.361449),
    9: (-1.0, -0.07379953, 0.094484481, -0.074095574, -0.01340429, 0.020683511, 0.0090825138, -0.0026312877, -0.0052566713, -0.0035375416, -0.00065442043, 0.00035812212, 0.00055149146, 0.00042539773, 0.00020124978, 3.7908012e-05, -2.597557e-05, -4.5639461e-05, 1.1767671e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.1932, 1.3804, 1.7725),  # 1
    (4.4649, 2.3447, None),
    (8.5974, 1.05, 1.53391),
    (1.0674, 0.7205, None),
    (1.8899, 2.2, 1.6336),  # 5
    (0.0, 0.22, None),
    (0.0, 0.2906, None),
    (0.0, 1.7538, 1.53391),
    (-1.1165, 1.5, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.3383, None),  # 11
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
