# Miniature camera lens, 6 elements, 3.837 mm, f/2

- lens: US10795132B2/embodiment-2
- source: US10795132B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.837
- f_number: 2
- half_field_deg: 42.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.837 mm at f/2, with a half field of
42.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.109 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.576 | 0.265 | 1.499 / 20.99 | element 1, asphere |
| 2 | 2.891 | 0.052 | air | asphere |
| 3 | 3.354 | 0.582 | 2.095 / 44.86 | element 2, asphere |
| 4 | 15.659 | 0.04 | air | asphere |
| 5 | 6.145 | 0.224 | 1.681 / 20.99 | element 3, asphere |
| 6 | 2.525 | 0.191 | air | asphere |
| 7 | 6.62 | 0.701 | 1.511 / 66.98 | element 4, asphere |
| 8 | -38.875 | 0.518 | air | asphere |
| 9 | -3.596 | 0.475 | 1.683 / 53.85 | element 5, asphere |
| 10 | -7.046 | 0.104 | air | asphere |
| 11 | 1.673 | 0.941 | 2.094 / 70 | element 6, asphere |
| 12 | 1.264 | 0.457 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.87654 | -3.2216742E-02 | -3.447532E-03 | -2.0371077E-02 | 1.9125667E-02 | -3.256952E-03 | -6.486815E-03 | -5.840643E-03 |
| 2 | 3.0532 | -2.6488941E-02 | -9.0905954E-02 | 4.0170169E-02 | 1.6081021E-02 | -2.6863176E-02 | -3.7311446E-02 | 5.066888E-03 |
| 3 | 7.2823 | -2.259945E-03 | -3.5559845E-02 | -4.33159E-02 | 2.3079837E-02 | 1.016E-04 | 2.2776261E-02 | -5.0650832E-02 |
| 4 | -141.43 | -5.058577E-02 | 3.4546624E-02 | -1.3104992E-01 | 5.850713E-02 | 9.900028E-03 | -1.2021867E-02 | 1.170488E-03 |
| 5 | -16.895 | -1.5757974E-01 | 2.3126637E-02 | -2.5721241E-02 | -3.1648984E-02 | 8.5063406E-02 | -3.2762898E-02 | 1.226985E-03 |
| 6 | -11.229 | -4.998359E-03 | 5.3379472E-02 | -1.3037082E-01 | 2.0255384E-01 | -1.2332903E-01 | 3.3290346E-02 | -4.331161E-03 |
| 7 | -11.121 | 8.381351E-03 | -1.7391429E-02 | 6.6331464E-02 | -5.401579E-02 | -2.115351E-03 | 2.5286249E-02 | -8.887919E-03 |
| 8 | 768.41 | -2.3177132E-02 | -8.0788062E-02 | 1.2641886E-01 | -9.5869889E-02 | 4.3201987E-02 | -6.414408E-03 | -3.23563E-04 |
| 9 | -85.913 | 1.5547699E-01 | -2.9753182E-01 | 3.9285589E-01 | -4.3832996E-01 | 3.0517488E-01 | -1.1624145E-01 | 1.7860202E-02 |
| 10 | -2.0222 | -9.5147317E-02 | 2.1117337E-01 | -2.6282741E-01 | 1.7428489E-01 | -6.5257896E-02 | 1.27E-02 | -9.8E-04 |
| 11 | -13.595 | -9.5147317E-02 | 3.084478E-02 | -3.195321E-03 | 4.54416E-05 | 4.13E-05 | 1.33E-06 | -9.56E-07 |
| 12 | -9.789 | -1.3785002E-01 | 1.5923147E-02 | -2.681823E-03 | 1.83661E-04 | 2.85E-06 | -6.27E-07 | -9.73E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.837 | mm | 0.0153 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.095147317), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
