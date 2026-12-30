"""Wide-angle lens, 3 elements, 1.4 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-413.7468, -0.035750645, 0.1142309, -0.070835525, 0.014836617, 0.0026536816, -0.00062328078, -0.00027391353, -2.2149188e-05, 1.2872702e-05, 6.2260049e-06, 1.3175666e-06, -2.0697099e-08, -1.1103928e-07, -6.4027932e-09, 1.9098273e-09, 6.2704265e-11, -5.4502305e-10, -6.1436483e-10),
    4: (-731625680000.0, -0.073937359, 0.29155237, -0.29974356, 0.10793369, 0.0065129146, -0.00040953577, 0.0096706298, 0.010447808, 0.0027096782, -0.0098758019, -0.03038662, -0.032371076, 0.038760469, 0.00015414816, 0.0021055085, 0.0, 0.0, 0.0),
    6: (-1.0, 0.054894469, -0.22330185, -0.083790178, -0.081707512, 0.30923759, 0.59048437, 0.64244367, 0.026087348, -1.643437, -4.9076276, -2.7125697, 12.024307, 6.7986606, -11.248741, 0.0, 0.0, 0.0, 0.0),
    7: (-0.69436608, 0.014859325, 0.11594221, -0.26797508, 0.091879602, 0.12432369, -0.0056269869, -0.11318742, 0.037803695, 0.0038424684, 0.0052989625, 0.0014760152, -0.0064090909, -0.0010915322, 0.00078777111, 0.0014575106, 0.0013835533, -0.00026542115, -0.00063086296),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (150.5336, 1.0449, 1.6779),  # 1
    (3.0924, 1.52, None),
    (9.9348, 3.0824, 1.69542),
    (50.0, 0.2757, None),
    (0.0, 0.2116, None),  # 5
    (-7.6926, 1.5673, 1.53391),
    (-1.0327, 0.5224, None),
    (0.0, 0.5224, 1.5168),
    (0.0, 1.7582, None),  # 9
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
