"""Miniature camera lens, 6 elements, 5.04 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.16318, -0.00092374, -0.00710043, 0.0123156, -0.0155706, 0.0085079, -0.00227208),
    3: (-1.0, -0.0470902, 0.0498349, -0.0161791, -0.0293442, 0.023427, -0.00546318),
    4: (-49.2878, -0.0920451, 0.136569, -0.0789929, -0.00255422, 0.0190111, -0.00496023),
    5: (-11.817, -0.0368393, 0.0861941, -0.0533325, 0.00985458, 0.00373897, -0.00101823),
    6: (-1.0, -0.0613928, 0.00157614, -0.0120789, 0.00916038, -0.00479202, -0.000124296),
    7: (-1.0, -0.0384187, -0.0123875, -0.00119347, 0.00141105, 0.000109611, -0.000269876),
    8: (-1.6904, 0.11783, -0.182575, 0.127286, -0.0581879, 0.0167284, -0.0020798),
    9: (-0.633449, 0.0850613, -0.0565013, 0.0341485, -0.0147911, 0.00388805, -0.000357253),
    10: (-50.0, -0.0866474, 0.0418113, -0.0139313, 0.00198771, -0.000141318, 4.68519e-06),
    11: (-6.14059, -0.0372231, 0.0050344, 0.00694401, -0.00336735, 0.000586587, -3.75902e-05),
    12: (-11.744, -0.0278714, 0.00774407, -0.000771374, 7.21453e-06, 4.17697e-06, -2.26577e-07),
    13: (-8.74572, -0.028716, 0.00573404, -0.000900821, 8.28672e-05, -4.0513e-06, 8.1158e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3, None),  # 1
    (2.27352, 0.793, 1.544),
    (26.9757, 0.107, None),
    (6.1879, 0.25, 1.64),
    (2.90084, 0.471, None),  # 5
    (36.9987, 0.727, 1.544),
    (-8.1733, 0.565, None),
    (-0.99339, 0.267, 1.64),
    (-1.37707, 0.05, None),
    (6.1072, 0.75, 1.544),  # 10
    (-1.51393, 0.265, None),
    (-9.1535, 0.449, 1.544),
    (1.60086, 0.0, None),
    (0.0, 0.7, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 0.818, None),  # 16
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
