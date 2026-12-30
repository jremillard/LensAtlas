"""Wide-angle lens, 3 elements, 0.43 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.022  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.57514, 0.92637, -11.248, 28.992, -21.71, 0.0, 0.0),
    2: (-0.791975, 6.7611, -79.528, 2354.7, -38197.0, 206650.0, 0.0),
    4: (-0.100458, -3.6731, 41.09, -872.15, 12845.0, -63390.0, 0.0),
    5: (-0.814275, 38.417, -911.2, 15727.0, -166550.0, 952180.0, -1944300.0),
    6: (-1.96399, 30.066, -977.75, 18022.0, -216510.0, 1394300.0, -3535600.0),
    7: (5.15868, 1.49, -30.504, 156.53, -240.93, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9615, 0.13, 1.544),  # 1
    (0.2471, 0.42, None),
    (0.0, 0.08, None),
    (0.438, 0.411, 1.544),
    (-0.2064, 0.04, None),  # 5
    (-0.5259, 0.332, 1.697),
    (0.965, 0.11, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.1431, None),  # 9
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
