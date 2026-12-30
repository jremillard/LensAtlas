"""Camera lens, 7 elements, 23.941 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13
    7: (-0.6884053, -0.00033806857, -0.00039731559, -0.00010724916, -1.6687845e-06, 1.2128268e-06, -1.0474674e-08, 5.2279487e-10, 6.1372419e-11, 3.3590719e-12, 3.168141e-14, 2.9565867e-16),
    8: (-0.8276646, -0.00041842453, -7.4527082e-05, -0.00012628946, 3.7720924e-07, 1.873455e-06, 2.1172242e-08, -2.9923476e-09, -1.8076624e-10, 2.3418557e-12, 2.7475526e-14, 2.2198238e-16),
    11: (0.0572428, 0.00050877706, -3.8970387e-06, 8.9428854e-06, 2.0407906e-07, -1.9488064e-07, -4.2895437e-09, 7.5434999e-10, 1.3083557e-10, 2.0605802e-12, 8.3937672e-15, -5.5629501e-16),
    12: (-0.0672766, 0.00064314635, 2.162092e-05, 3.622644e-06, -3.9753407e-08, -8.1436235e-08, -1.6212998e-09, -9.8415989e-10, 9.4126126e-11, 4.1782545e-12, 1.203134e-13, 3.0664456e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-29.5448, 0.71, 1.64769),  # 1
    (9.202, 3.259, 1.883),
    (25.7472, 0.1, None),
    (12.6172, 2.933, 1.804),
    (130.8193, 1.421, None),  # 5
    (0.0, 0.575, None),
    (13.288, 1.0, 1.68893),
    (10.9101, 2.159, None),
    (80.308, 5.915, 1.72916),
    (-11.3907, 0.1, None),  # 10
    (-17.2229, 1.579, 1.49023),
    (-26.7866, 3.227, None),
    (-10.9064, 1.0, 1.58144),
    (44800600.7662, 10.10515, None),  # 14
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
