"""Miniature camera lens, 5 elements, 3.87 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (0.0008191, 0.046722147, -1.1611541, 3.373717, 3.0290762, -43.400857, 115.54144, -150.66088, 99.922254, -27.042508),
    3: (-5.7127139, -0.11761086, 0.15519716, -2.6817037, 12.871593, -33.941262, 52.886878, -48.595585, 24.509128, -5.2976748),
    4: (12.270702, -0.066900825, 1.5318569, -2.7867029, -5.6979842, 34.144571, -68.252484, 72.332798, -40.157654, 9.1569466),
    5: (-11.000009, 0.16855064, 0.49221014, -1.9699231, 5.4498915, -12.724336, 21.218812, -22.417555, 13.469769, -3.4712626),
    6: (-1.52194916, -0.22576245, 2.0786067, -8.6724175, 26.253256, -54.769626, 75.913273, -65.372217, 31.264227, -6.3088278),
    7: (-4.6051858, -1.1912378, 2.5214943, -2.1863501, 1.585862, -5.0666119, 12.174442, -13.818543, 7.5526178, -1.6307936),
    8: (-10.9896263, -0.071715498, 2.3422079, -11.099582, 25.717494, -35.480981, 30.512747, -16.02274, 4.6783367, -0.57863736),
    9: (-5.5031772, -0.34114623, 0.27582806, -0.10745595, 0.20901929, -0.29289515, 0.1820821, -0.052279641, 0.0023138949, 0.0016192282),
    10: (-4.1565915, 0.037146643, -0.20594692, 0.56228917, -1.0325426, 1.1739396, -0.81797071, 0.34352798, -0.080022331, 0.007933383),
    11: (-11.000009, 0.061422362, -0.017722568, 0.016522995, -0.17462912, 0.25281878, -0.17237769, 0.065324146, -0.013301887, 0.0011298307),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0828, None),  # 1
    (2.0881, 0.6793, 1.54488),
    (-2.8601, 0.0998, None),
    (-3.9828, 0.2501, 1.63351),
    (70.826, 0.5741, None),  # 5
    (-0.9055, 0.4262, 1.54488),
    (-0.7275, 0.2148, None),
    (-10.3044, 0.55, 1.63351),
    (4.1241, 0.3726, None),
    (-5.4045, 0.4992, 1.54488),  # 10
    (36.3812, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.3375, None),  # 13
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
