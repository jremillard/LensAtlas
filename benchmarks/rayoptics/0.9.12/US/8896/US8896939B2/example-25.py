"""Miniature camera lens, 4 elements, 0.81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.1203144, -0.014922177, -0.0011057907, 1.226539e-05, 4.6807696e-05, 1.5669432e-05, 7.6886013e-07, -6.9972453e-07, -2.7318005e-07, -7.3804821e-08, 2.8075729e-09, 7.1071572e-09, 2.2665644e-09, 9.3651468e-10, -1.0945731e-10, -1.0256105e-10, -2.427073e-11, 8.4487511e-12),
    4: (-1.0, 0.14628587, 0.0063017455, -0.051717128, 0.025032113, 0.015440033, 0.0031938636, -0.001040021, -0.0013992347, -0.00085474061, -0.00038670595, -0.00011404243, 1.1648874e-06, 2.0993228e-05, 2.9069908e-05, 1.8220691e-05, 6.5870933e-06, -1.8200537e-06, -2.5470288e-06),
    5: (-1.0, 0.054749477, -0.047401933, 0.05387498, -0.0022897915, -0.0025881279, -0.00046462627, -0.00072947495, -0.00024590658, 0.00044966266, 0.00017137181, 2.6350131e-05, -1.3710897e-05, -1.8144646e-05, -1.3420018e-05, -1.0563392e-05, -1.0772354e-05, -4.7181504e-07, 3.8781104e-06),
    6: (-1.0, -0.012468997, 0.17262376, -0.23164004, 0.040612148, 0.14752492, 0.015731613, -0.21578345, -0.31305341, -0.22953866, 0.064936794, 0.59013521, 1.1755377, 0.93765846, 0.99647396, -2.5186928, -3.6970092, -6.5278757, 10.815726),
    8: (-1.0, -0.015827643, -0.1101038, -0.90987493, 4.2242195, -4.352685, -6.8404692, -0.22707595, 29.835995, 34.941141, -50.752963, -116.15801, -73.961297, 66.546863, 231.85791, 640.50224, 211.75331, -2444.489, 1375.6663),
    9: (-1.0, 0.010647852, -0.03384803, 0.0019873223, -0.013445561, 0.047504645, 0.014767126, -0.0260622, -0.032714519, -0.018690717, 0.0035545372, 0.017485472, 0.017722559, 0.0099312839, -0.00087747712, -0.0092659972, -0.010445366, -0.0060635409, 0.0098890364),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.3709, 1.25, 1.7725),  # 1
    (4.2759, 2.8949, None),
    (-1.85, 1.1524, 1.53391),
    (2.55, 0.1964, None),
    (1.5504, 2.8232, 1.6336),  # 5
    (0.0, 0.2152, None),
    (0.0, 0.205, None),
    (0.0, 1.7883, 1.53391),
    (-0.9023, 1.0, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.3692, None),  # 11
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
