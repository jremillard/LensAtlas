"""Miniature camera lens, 4 elements, 0.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.12080988, -0.014784758, -0.0010885353, 1.0993172e-05, 4.5129608e-05, 1.4976964e-05, 5.5851156e-07, -7.5084983e-07, -2.8253746e-07, -7.4582071e-08, 3.1210233e-09, 7.3169396e-09, 2.3448836e-09, 9.5855059e-10, -1.04916e-10, -1.0220061e-10, -2.4539504e-11, 8.2432386e-12),
    4: (-1.0, 0.12379169, 0.011175202, -0.051820402, 0.024808675, 0.015354077, 0.0031693819, -0.0010435783, -0.0013959069, -0.00084940586, -0.00038140505, -0.00010968175, 4.3013184e-06, 2.2986995e-05, 3.0172028e-05, 1.8715318e-05, 6.7171828e-06, -1.8772365e-06, -2.677432e-06),
    5: (-1.0, 0.042804392, -0.049905623, 0.054198161, -0.0020091797, -0.0024395456, -0.00038025641, -0.00067851413, -0.0002160248, 0.00046557069, 0.00017863152, 2.88769e-05, -1.3358333e-05, -1.8520354e-05, -1.3841079e-05, -1.0793291e-05, -1.078997e-05, -3.3790494e-07, 4.090216e-06),
    6: (-1.0, -0.015605966, 0.17893557, -0.22989947, 0.043540592, 0.15473403, 0.02437299, -0.21137109, -0.31786478, -0.24542581, 0.040639775, 0.56106517, 1.156337, 0.94584517, 1.0220895, -2.4904209, -3.593379, -6.4240868, 10.539422),
    8: (-1.0, -0.013796547, -0.15859944, -0.94275326, 4.2341516, -4.3007565, -6.7831155, -0.24536428, 29.61484, 34.36473, -51.787784, -117.52494, -74.949932, 67.804018, 239.01505, 658.76276, 243.47176, -2418.3382, 1295.2504),
    9: (-1.0, 0.012634772, -0.040577, -0.0034331189, -0.017664321, 0.044814576, 0.013538049, -0.026225873, -0.032297434, -0.018105224, 0.0040338227, 0.017724115, 0.017698543, 0.009697634, -0.0012263719, -0.0096218071, -0.010703654, -0.0061350835, 0.010073497),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.1498, 1.25, 1.7725),  # 1
    (4.2669, 2.8734, None),
    (-1.8499, 1.2, 1.53391),
    (2.6487, 0.539, None),
    (1.479, 2.5673, 1.6336),  # 5
    (200.0, 0.2166, None),
    (0.0, 0.2039, None),
    (-8.1763, 1.7823, 1.53391),
    (-0.9287, 1.2, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.17, None),  # 11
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
