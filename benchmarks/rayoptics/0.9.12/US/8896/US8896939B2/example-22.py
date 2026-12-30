"""Miniature camera lens, 4 elements, 0.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.11763294, -0.014649613, -0.0010142573, 2.281545e-05, 4.4275237e-05, 1.3675267e-05, 1.8785587e-08, -9.0528186e-07, -3.1275375e-07, -7.6537364e-08, 4.8005891e-09, 8.3713816e-09, 2.7502494e-09, 1.0763121e-09, -7.912686e-11, -1.0071252e-10, -2.6710039e-11, 6.6275647e-12),
    4: (-1.0, 0.087697195, 0.021605446, -0.050795706, 0.025253558, 0.015533022, 0.003177298, -0.0011021086, -0.0014614586, -0.00089878536, -0.00041132146, -0.00012488889, -1.9762694e-06, 2.116874e-05, 3.0159245e-05, 1.9152211e-05, 7.0961174e-06, -1.6853458e-06, -2.6424498e-06),
    5: (-1.0, 0.017277918, -0.034285689, 0.056053486, -0.0016910907, -0.0023359968, -0.00033673201, -0.00063717181, -0.00017307424, 0.0004914346, 0.00019384389, 3.8604406e-05, -1.2498711e-05, -2.2203009e-05, -1.8630062e-05, -1.4742738e-05, -1.305276e-05, -8.6621935e-07, 4.9454311e-06),
    6: (-1.0, -0.020140004, 0.21593002, -0.22540522, 0.028644979, 0.14729528, 0.043805665, -0.1770327, -0.30011137, -0.28394017, -0.072610255, 0.39329276, 0.99964059, 0.94461729, 1.3910286, -1.9645452, -2.3634996, -5.8106754, 7.2901217),
    8: (-1.0, -0.0078637476, -0.16402903, -0.88690702, 4.2876137, -4.3470074, -6.9749508, -0.52010918, 29.550238, 34.948506, -49.906845, -113.95213, -70.467525, 69.366728, 228.76582, 620.60246, 165.86757, -2485.2945, 1542.1757),
    9: (-1.0, 0.00058924992, -0.031525739, -0.012377806, -0.017926325, 0.048345612, 0.016308376, -0.025558145, -0.033186245, -0.0195789, 0.0027265117, 0.016972712, 0.017588972, 0.010110658, -0.00051767679, -0.0088864657, -0.010211333, -0.0061289279, 0.0093869821),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.0995, 1.25, 1.7725),  # 1
    (4.1771, 2.7961, None),
    (-1.9501, 1.1513, 1.53391),
    (2.65, 0.5376, None),
    (1.5034, 2.3741, 1.6336),  # 5
    (14.7189, 0.2204, None),
    (0.0, 0.2039, None),
    (-9.5, 1.7312, 1.53391),
    (-0.9537, 1.2, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.3453, None),  # 11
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
