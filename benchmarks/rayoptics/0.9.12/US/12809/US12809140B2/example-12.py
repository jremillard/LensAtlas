"""US12809140B2/example-12: zoom lens, 17 elements, 17.75 to 278.66 mm, f/3.5 to 6.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (17.75, 3.5, 0.6949, 35.0956, 1.3112, 9.3903, 11.9914),
    2: (60.35, 4.89, 33.1822, 14.6939, 2.251, 4.0886, 36.5469),
    3: (278.66, 6.3, 78.2663, 0.6938, 4.999, 1.199, 56.3541),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-5.9999948, -5.0402917e-07, -3.9503842e-08, 1.6239241e-09, -2.1494099e-13, -3.5739693e-14),
    23: (-4.5728782, -2.1693014e-08, 2.3542842e-08, 3.5890722e-10, 6.6671969e-12, -2.5628444e-14),
    24: (-2.2030303, -7.4047831e-06, 1.2938356e-07, -1.5971532e-09, 8.7030369e-12, -6.9409247e-15),
    25: (0.1831381, 2.2219212e-05, 6.5781572e-08, -8.9919218e-10, 3.0857943e-12, 4.7603094e-15),
    26: (-6.0000069, 1.3840995e-05, -1.0689142e-07, 3.8550367e-10, 1.7407554e-12, -6.5817586e-14),
    27: (-1.35379492, 2.5435874e-05, -1.7650352e-07, 2.2656635e-09, -2.8122025e-11, 6.446422e-14),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (169.0991, 1.6913, (1.95375, 32.32)),  # 1
        (84.9976, 7.5628, (1.497, 81.55)),
        (-454.0866, 0.1, None),
        (87.1813, 5.7152, (1.595, 67.84)),
        (2041.7799, d5, None),  # 5
        (-123259.4458, 0.8732, (1.8042, 46.5)),
        (23.6254, 4.4955, None),
        (-167.5043, 0.7291, (1.72903, 54.04)),
        (20.9433, 0.141, None),
        (21.5689, 4.4429, (1.9068, 21.4)),  # 10
        (186.5685, 1.831, None),
        (-46.738, 0.6896, (1.772, 49.98)),
        (-310.245, d13, None),
        (33.511, 3.1712, (1.76182, 26.53)),
        (-93.6093, 5.0419, None),  # 15
        (0.0, 2.1037, None),  # 16: stop
        (26.7571, 4.1898, (1.43425, 94.77)),
        (-25.7873, 0.642, (2.00178, 19.32)),
        (66.6632, 0.0998, None),
        (24.1944, 3.3466, (1.4586, 90.17)),  # 20
        (-83.3341, d21, None),
        (-62.4039, 0.6431, (1.61996, 63.93)),
        (38.9435, d23, None),
        (21.5737, 4.9262, (1.80337, 45.49)),
        (-34.2054, 1.1936, None),  # 25
        (271.6831, 0.6419, (1.8042, 46.5)),
        (19.6336, 9.3046, None),
        (56.6509, 7.7511, (1.82115, 24.06)),
        (-13.2742, 0.6713, (1.90068, 37.12)),
        (-71.0413, 0.8573, None),  # 30
        (-35.5879, 0.6789, (2.001, 29.12)),
        (-6099.6231, d32, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
